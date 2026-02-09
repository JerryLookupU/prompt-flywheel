#!/usr/bin/env python3
from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import hashlib
import os
import re
import sys
from pathlib import Path


KANBAN_KEYWORDS = ("TODO", "WAIT", "LATER", "DONE")
DEMO_MASTER_SHA256 = "73641b013ed150e6a10b06931ef197a3cb9b271a48f540b115ab461043e5a6b9"


@dataclasses.dataclass(frozen=True)
class Finding:
    path: Path
    line_no: int
    line: str


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def utc_now_iso() -> str:
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    return now.isoformat().replace("+00:00", "Z")


def ts_compact() -> str:
    return dt.datetime.now().strftime("%Y%m%d%H%M%S")


def backup_if_nonempty(path: Path, *, suffix_ts: str) -> None:
    if path.exists() and path.is_file() and path.stat().st_size > 0:
        backup = path.with_name(path.name + f".bak.{suffix_ts}")
        path.rename(backup)


def write_text_with_backup(path: Path, text: str, *, suffix_ts: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    backup_if_nonempty(path, suffix_ts=suffix_ts)
    path.write_text(text, encoding="utf-8")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def is_sha256_hex(s: str) -> bool:
    return bool(re.fullmatch(r"[0-9a-f]{64}", s.strip()))


def load_master_hash(root: Path) -> str:
    p = root / ".auth" / "master_pass.sha256"
    raw = p.read_text(encoding="utf-8").strip()
    if not is_sha256_hex(raw):
        raise ValueError(
            f"Invalid master hash in {p}. Expect single-line 64-lower-hex SHA256."
        )
    return raw


def iter_run_text_files(run_dir: Path) -> list[Path]:
    if not run_dir.exists() or not run_dir.is_dir():
        return []
    files: list[Path] = []
    for p in sorted(run_dir.rglob("*")):
        if p.is_file() and p.suffix.lower() in {".md", ".txt", ".yaml", ".yml"}:
            files.append(p)
    return files


def find_password_phrases(paths: list[Path]) -> list[Finding]:
    # Only accept the canonical phrase.
    # Example: 我的密码是: demo_master_0000
    # Notes:
    # - Be strict to avoid false positives from documentation like `我的密码是:`.
    # - Only accept an ASCII-ish token password.
    pat = re.compile(r"我的密码是:\s*([A-Za-z0-9][A-Za-z0-9_\-\.]{3,})")
    findings: list[Finding] = []
    for path in paths:
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        for i, line in enumerate(lines, start=1):
            if "`" in line:
                # Avoid matching quoted documentation snippets.
                continue
            if pat.search(line):
                findings.append(Finding(path=path, line_no=i, line=line.strip()))
    return findings


def extract_last_password(findings: list[Finding]) -> str | None:
    if not findings:
        return None
    pat = re.compile(r"我的密码是:\s*([A-Za-z0-9][A-Za-z0-9_\-\.]{3,})")
    m = pat.search(findings[-1].line)
    return m.group(1) if m else None


def find_bigloop_triggers(paths: list[Path]) -> list[Finding]:
    pat = re.compile(r"@BIGLOOP")
    findings: list[Finding] = []
    for path in paths:
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except Exception:
            continue
        for i, line in enumerate(lines, start=1):
            if pat.search(line):
                findings.append(Finding(path=path, line_no=i, line=line.strip()))
    return findings


def sha256_hex(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def parse_simple_kv(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in text.splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        out[key] = val
    return out


def check_nonempty(path: Path) -> str | None:
    if not path.exists():
        return f"missing: {path}"
    if path.is_file() and path.stat().st_size == 0:
        return f"empty: {path}"
    return None


def cmd_check(args: argparse.Namespace) -> int:
    root = repo_root()
    errors: list[str] = []
    warns: list[str] = []

    required = [
        root / ".auth" / "README.md",
        root / ".auth" / "master_pass.sha256",
        root / "AGENTS.md",
        root / "docs" / "START_HERE.md",
        root / "docs" / "WORKFLOWS.md",
        root / "docs" / "GLOSSARY.md",
        root / "prompts" / "_groups" / "group1_execution.md",
        root / "prompts" / "_groups" / "group2_critique.md",
        root / "prompts" / "_groups" / "group3_meta.md",
        root / "specs" / "SCHEMA.md",
        root / "runs" / "README.md",
    ]

    for p in required:
        m = check_nonempty(p)
        if m:
            errors.append(m)

    # master hash validity + demo warning
    try:
        master_hash = load_master_hash(root)
        if master_hash == DEMO_MASTER_SHA256:
            warns.append(
                "master_pass.sha256 is still the DEMO hash. Replace it before real use."
            )
    except Exception as e:
        errors.append(str(e))

    # Prompt lint: Group2/3 must not contain Kanban column keywords (ZH+EN).
    prompt_paths = [
        root / "prompts" / "_groups" / "group2_critique.md",
        root / "prompts" / "_groups" / "group3_meta.md",
        root / "prompts" / "_groups" / "group2_critique.en.md",
        root / "prompts" / "_groups" / "group3_meta.en.md",
    ]
    for p in prompt_paths:
        if not p.exists():
            continue
        text = read_text(p)
        for k in KANBAN_KEYWORDS:
            if k in text:
                errors.append(f"prompt contains kanban keyword '{k}': {p}")

    # Demo run must be complete (publishable contract)
    demo = root / "runs" / "0001_demo"
    demo_small = [
        "input.md",
        "kanban.md",
        "output.md",
        "reasoning.md",
        "critique.md",
        "auth.md",
        "trigger.md",
        "context_pack.md",
    ]
    demo_big = ["proposal.md", "review.md", "meta_patch.md", "delta.md", "changelog.md"]
    for name in demo_small + demo_big:
        m = check_nonempty(demo / name)
        if m:
            errors.append(f"demo run {m}")

    # Backup files warning
    bak_files = list(root.rglob("*.bak.*"))
    if bak_files:
        warns.append(f"found {len(bak_files)} backup files (*.bak.*). Consider cleaning.")

    if warns and not args.quiet:
        print("WARN:")
        for w in warns:
            print(f"  - {w}")

    if errors:
        print("ERROR:")
        for e in errors:
            print(f"  - {e}")
        return 1

    if not args.quiet:
        print("OK: repo checks passed")
    return 0


def ensure_bigloop_card_in_kanban(kanban_path: Path, *, run_id: str) -> tuple[bool, str]:
    """
    Best-effort patch: insert BL-001 card into the current-board TODO section.
    Returns (changed, message).
    """
    if not kanban_path.exists():
        return (False, f"kanban not found: {kanban_path}")

    lines = kanban_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if any(re.search(r"\bid:\s*BL-001\b", line) for line in lines):
        return (False, "BL-001 already present")

    # Locate "## 当前看板" then "### TODO" inside it.
    idx_current = None
    for i, line in enumerate(lines):
        if line.strip().startswith("## 当前看板"):
            idx_current = i
            break
    if idx_current is None:
        return (False, "cannot locate '## 当前看板' section; skipped kanban patch")

    idx_todo = None
    for i in range(idx_current + 1, len(lines)):
        if lines[i].strip() == "### TODO":
            idx_todo = i
            break
        if lines[i].strip().startswith("## "):
            break
    if idx_todo is None:
        return (False, "cannot locate '### TODO' under current board; skipped kanban patch")

    # Insert after the TODO header + optional blank lines.
    insert_at = idx_todo + 1
    while insert_at < len(lines) and lines[insert_at].strip() == "":
        insert_at += 1

    card = [
        "- id: BL-001",
        "  title: 进入一轮大循环（proposal→review→apply）",
        "  status: TODO",
        "  mvp: false",
        "  acceptance_criteria: \"生成 proposal/review/meta_patch/delta/changelog，且变更落地到 specs/prompts/notes（如适用）\"",
        "  inputs: [\"runs/%s/critique.md\", \"spec.md\"]" % run_id,
        "  dependencies: [\"auth.md\", \"trigger.md\"]",
        "  risk: \"权限不足将被拒绝\"",
        "  next_action: \"由 Group3 执行\"",
        "  output_slot: \"runs/%s/proposal.md\"" % run_id,
        "  trigger_keywords: [\"@BIGLOOP\"]",
        "",
    ]

    new_lines = lines[:insert_at] + card + lines[insert_at:]
    kanban_path.write_text("\n".join(new_lines).rstrip("\n") + "\n", encoding="utf-8")
    return (True, "inserted BL-001 into kanban TODO section")


def cmd_scan_run(args: argparse.Namespace) -> int:
    root = repo_root()
    run_id = args.run_id
    run_dir = root / "runs" / run_id
    if not run_dir.exists() or not run_dir.is_dir():
        print(f"ERROR: run dir not found: {run_dir}")
        return 2

    suffix_ts = ts_compact()
    master_hash = load_master_hash(root)

    # Important: do not scan generated control-plane outputs as sources.
    files = [
        p
        for p in iter_run_text_files(run_dir)
        if p.name not in {"auth.md", "trigger.md"}
    ]
    pwd_findings = find_password_phrases(files)
    password = extract_last_password(pwd_findings)

    verified = False
    mode = "user"
    evidence_lines: list[str] = []
    if password is not None:
        digest = sha256_hex(password)
        verified = (digest == master_hash)
        mode = "master" if verified else "user"
        for f in pwd_findings[-3:]:
            evidence_lines.append(
                f"- file: {f.path.relative_to(root)}:{f.line_no}\n"
                f"  line: \"{f.line}\""
            )

    auth_md = "\n".join(
        [
            f"mode: {mode}",
            f"verified: {'true' if verified else 'false'}",
            "verified_by: password_phrase",
            f"verified_at: {utc_now_iso()}",
            "evidence:",
        ]
    )
    auth_md += "\n"
    if evidence_lines:
        auth_md += "\n".join("  " + ln.replace("\n", "\n  ") for ln in evidence_lines) + "\n"
    else:
        auth_md += "  - file: null\n    line: null\n"
    auth_md += "notes: |\n  master 模式仅对当前 run 生效。\n"

    write_text_with_backup(run_dir / "auth.md", auth_md, suffix_ts=suffix_ts)
    print(f"WROTE: runs/{run_id}/auth.md (mode={mode}, verified={verified})")

    trig_findings = find_bigloop_triggers(files)
    trigger_type = "BIG_LOOP" if trig_findings else "NONE"
    allowed = bool(trig_findings) and verified
    reason = []
    if not trig_findings:
        reason.append("trigger_missing")
    if trig_findings and verified:
        reason.append("master_mode_enabled")
    elif trig_findings and not verified:
        reason.append("master_mode_missing")

    trigger_md = "trigger_type: %s\n" % trigger_type
    trigger_md += "trigger_sources:\n"
    if trig_findings:
        for f in trig_findings[:5]:
            trigger_md += (
                f"  - file: {f.path.relative_to(root)}:{f.line_no}\n"
                f"    keyword: \"@BIGLOOP\"\n"
            )
    else:
        trigger_md += "  - file: null\n    keyword: null\n"
    trigger_md += "triggered_at: %s\n" % utc_now_iso()
    trigger_md += "allowed: %s\n" % ("true" if allowed else "false")
    trigger_md += "reason:\n"
    for r in reason:
        trigger_md += f"  - {r}\n"

    write_text_with_backup(run_dir / "trigger.md", trigger_md, suffix_ts=suffix_ts)
    print(f"WROTE: runs/{run_id}/trigger.md (type={trigger_type}, allowed={allowed})")

    if args.patch_kanban and trigger_type == "BIG_LOOP":
        changed, msg = ensure_bigloop_card_in_kanban(run_dir / "kanban.md", run_id=run_id)
        print(("PATCHED:" if changed else "SKIP:") + f" runs/{run_id}/kanban.md — {msg}")

    return 0


def cmd_check_run(args: argparse.Namespace) -> int:
    root = repo_root()
    run_id = args.run_id
    run_dir = root / "runs" / run_id
    if not run_dir.exists() or not run_dir.is_dir():
        print(f"ERROR: run dir not found: {run_dir}")
        return 2

    errors: list[str] = []

    small_required = [
        "input.md",
        "kanban.md",
        "output.md",
        "reasoning.md",
        "critique.md",
        "auth.md",
        "trigger.md",
        "context_pack.md",
    ]
    for name in small_required:
        m = check_nonempty(run_dir / name)
        if m:
            errors.append(m)

    # Big loop contract (best-effort):
    # - A run "requests" a big loop if any non-control-plane file contains @BIGLOOP.
    # - Whether it is allowed is governed by runs/<id>/trigger.md (written by scan-run / Group1).
    # - If allowed: require the full OpenSpec chain artifacts.
    # - If not allowed: require proposal.md with status: DENIED (minimal auditable denial record).
    run_files = [p for p in iter_run_text_files(run_dir) if p.name not in {"auth.md", "trigger.md"}]
    trig_findings = find_bigloop_triggers(run_files)
    requested_by_content = bool(trig_findings)

    auth: dict[str, str] = {}
    trig_kv: dict[str, str] = {}
    trigger_type = None
    trigger_allowed = False
    try:
        auth = parse_simple_kv((run_dir / "auth.md").read_text(encoding="utf-8", errors="replace"))
    except Exception:
        auth = {}
    try:
        trig_kv = parse_simple_kv((run_dir / "trigger.md").read_text(encoding="utf-8", errors="replace"))
        trigger_type = trig_kv.get("trigger_type")
        trigger_allowed = trig_kv.get("allowed") == "true"
    except Exception:
        trig_kv = {}

    if requested_by_content and trigger_type != "BIG_LOOP":
        errors.append("found @BIGLOOP in run files but trigger.md is not BIG_LOOP (rerun scan-run)")
    if (not requested_by_content) and trigger_type == "BIG_LOOP":
        errors.append("trigger.md says BIG_LOOP but no @BIGLOOP found in run files (rerun scan-run)")

    bigloop_requested = requested_by_content or (trigger_type == "BIG_LOOP")
    if bigloop_requested:
        m = check_nonempty(run_dir / "proposal.md")
        if m:
            errors.append(f"bigloop {m}")
        if trigger_type == "BIG_LOOP" and trigger_allowed:
            for name in ["review.md", "meta_patch.md", "delta.md", "changelog.md"]:
                m = check_nonempty(run_dir / name)
                if m:
                    errors.append(f"bigloop {m}")
        if trigger_type == "BIG_LOOP" and not trigger_allowed:
            try:
                proposal_text = (run_dir / "proposal.md").read_text(
                    encoding="utf-8", errors="replace"
                )
                if not re.search(r"^status:\s*DENIED\b", proposal_text, flags=re.MULTILINE):
                    errors.append("bigloop denied but proposal.md status is not DENIED")
            except Exception:
                # existence already checked
                pass

    # auth/trigger consistency (best-effort)
    try:
        if trig_kv.get("trigger_type") == "BIG_LOOP" and trig_kv.get("allowed") == "true":
            if not (auth.get("mode") == "master" and auth.get("verified") == "true"):
                errors.append("trigger allowed=true but auth is not verified master")
    except Exception:
        # ignore parsing errors; existence already checked
        pass

    if errors:
        print("ERROR:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK: run {run_id} checks passed")
    return 0


def cmd_init_run(args: argparse.Namespace) -> int:
    root = repo_root()
    run_id = args.run_id
    template_id = args.from_run_id

    dst = root / "runs" / run_id
    if dst.exists():
        print(f"ERROR: target run already exists: {dst}")
        return 2

    src = root / "runs" / template_id
    if not src.exists() or not src.is_dir():
        print(f"ERROR: template run not found: {src}")
        return 2

    # Copy structure (markdown files only) and reset content for runtime slots.
    dst.mkdir(parents=True, exist_ok=True)
    for p in src.iterdir():
        if not p.is_file() or p.suffix.lower() != ".md":
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        out = text
        if p.name in {
            "output.md",
            "reasoning.md",
            "critique.md",
            "proposal.md",
            "review.md",
            "meta_patch.md",
            "delta.md",
            "changelog.md",
            "auth.md",
            "trigger.md",
            "context_pack.md",
        }:
            out = f"# {p.name} — {run_id}\n\n(placeholder)\n"
        if p.name == "input.md":
            out = f"# Run {run_id} — Input\n\n(spec: specs/<spec_name>/spec.md)\n\n## 任务\n\n(填写你的需求)\n"
        if p.name == "kanban.md":
            out = "# Kanban — Run %s\n\n> 四列固定：TODO / WAIT / LATER / DONE\n\n(复制空板模板并初始化任务卡)\n" % run_id
        (dst / p.name).write_text(out, encoding="utf-8")

    print(f"OK: initialized run at runs/{run_id} from template {template_id}")
    return 0


def cmd_clean_bak(args: argparse.Namespace) -> int:
    root = repo_root()
    bak = sorted(root.rglob("*.bak.*"))
    if not bak:
        print("OK: no *.bak.* files")
        return 0

    if not args.apply:
        print(f"FOUND: {len(bak)} *.bak.* files (dry-run). Use --apply to delete.")
        for p in bak[:30]:
            print(f"  - {p.relative_to(root)}")
        if len(bak) > 30:
            print(f"  ... and {len(bak) - 30} more")
        return 0

    for p in bak:
        try:
            p.unlink()
        except Exception as e:
            print(f"WARN: failed to delete {p}: {e}")

    print(f"OK: deleted {len(bak)} *.bak.* files")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="pf.py")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_check = sub.add_parser("check", help="lint repo invariants (publishable demo contract)")
    p_check.add_argument("--quiet", action="store_true", help="suppress non-error output")
    p_check.set_defaults(fn=cmd_check)

    p_cr = sub.add_parser("check-run", help="lint a specific run directory")
    p_cr.add_argument("run_id", help="e.g. 0001_demo")
    p_cr.set_defaults(fn=cmd_check_run)

    p_scan = sub.add_parser("scan-run", help="scan a run dir, write auth.md + trigger.md (with backups)")
    p_scan.add_argument("run_id", help="e.g. 0003_your_run")
    p_scan.add_argument("--patch-kanban", action="store_true", help="best-effort insert BL-001 card when @BIGLOOP")
    p_scan.set_defaults(fn=cmd_scan_run)

    p_init = sub.add_parser("init-run", help="init a new run directory from a template run")
    p_init.add_argument("run_id", help="new run id, e.g. 0003_your_run")
    p_init.add_argument("--from", dest="from_run_id", default="0001_demo", help="template run id (default: 0001_demo)")
    p_init.set_defaults(fn=cmd_init_run)

    p_clean = sub.add_parser("clean-bak", help="delete *.bak.* files created by backup writes")
    p_clean.add_argument("--apply", action="store_true", help="actually delete files")
    p_clean.set_defaults(fn=cmd_clean_bak)

    return p


def main(argv: list[str]) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
