# Prompt Flywheel Manual (EN)

> A “file-based state machine” repo for running a prompt flywheel: separate **delivery (small loop)** from **governance (big loop)** with fixed file slots, so agents can run reliably with minimal context and remain auditable.

---

## 1. Four non-negotiables

1) **Sources of truth**: only `specs/` and `prompts/` define rules. `runs/` is record-only.  
2) **Outputs must be written to files**: do not leave final results only in chat.  
3) **Three groups must not cross boundaries**: Group1 delivers, Group2 diagnoses, Group3 governs.  
4) **System changes must go through the Big Loop**: changing `specs/`, `prompts/`, or `notes/permanent/` requires an OpenSpec evidence chain (proposal→review→apply→delta→changelog) and master permission for controlled assets.

---

## 2. Repository layout (high-frequency paths)

```text
prompt-flywheel/
  specs/           # executable specs (source of truth)
  prompts/         # group master prompts + optional business prompts (source of truth)
  cases/           # replayable cases (regression + spec growth)
  runs/            # run records (inputs/outputs per iteration)
  notes/           # inspiration/thinking/permanent + promotion records
  docs/            # onboarding/workflows/glossary/manual
  tools/           # operational checklists
  scripts/         # pf.py: check/scan/init utilities
  bin/             # prompt-flywheel CLI entrypoint
  .auth/           # master permission gate (hash)
```

---

## 3. The three groups (Group1 / Group2 / Group3)

- **Group1 (Execution)**: delivery-focused.
  - Allowed: use Kanban, produce `output.md`, update `kanban.md`.
  - Required: write `reasoning.md`; scan permissions/triggers and write `auth.md` / `trigger.md`.
  - Forbidden: modifying `specs/`, `prompts/`, `notes/permanent/`.

- **Group2 (Critique)**: diagnosis-only.
  - Allowed: evidence-based issues, attribution, directional recommendations (no final deliverable).
  - Forbidden: producing publish-ready deliverables; rewriting `output.md`.

- **Group3 (Meta / Evolution)**: governance and system evolution.
  - Allowed: update `specs/`, `prompts/`, workflow docs, and controlled `notes/permanent/`.
  - Required: OpenSpec evidence chain in `runs/<run_id>/`.
  - If not master: must deny and write `proposal.md` with `status: DENIED`.

Master prompt entrypoints:
- `prompts/_groups/group1_execution.md`
- `prompts/_groups/group2_critique.md`
- `prompts/_groups/group3_meta.md`

---

## 4. Small Loop (delivery loop)

Goal: reliably produce an **evaluable deliverable**.

### 4.1 Inputs (fixed slots)

- `specs/<spec_name>/spec.md`
- `runs/<run_id>/input.md`
- `runs/<run_id>/kanban.md`
- (optional) `runs/<run_id>/context_pack.md`

### 4.2 Outputs (fixed slots)

- Group1 outputs:
  - `runs/<run_id>/output.md`
  - `runs/<run_id>/reasoning.md`
  - updated `runs/<run_id>/kanban.md`
  - control plane: `runs/<run_id>/auth.md`, `runs/<run_id>/trigger.md`
  - (recommended) `runs/<run_id>/context_pack.md`
- Group2 outputs:
  - `runs/<run_id>/critique.md` (PASS/FAIL + issues + attribution + recommendations)

### 4.3 PASS / FAIL routing

- **PASS**: the run ends.
- **FAIL**: first fix missing info (write into `input.md` or push questions to Kanban WAIT), then rerun Group1→Group2. Enter the Big Loop if needed.

---

## 5. Big Loop (OpenSpec governance loop)

Goal: evolve the system so future small loops become more reliable.

### 5.1 Trigger + permission (both required)

- Trigger: `@BIGLOOP` appears in any `runs/<run_id>/` file
- Permission: the passphrase appears in any `runs/<run_id>/` file

  ```text
  我的密码是: <password>
  ```

Group1 (or the CLI) will:
- compute `SHA256(password)` and compare with `.auth/master_pass.sha256`
- write `runs/<run_id>/auth.md` and `runs/<run_id>/trigger.md`

### 5.2 Allowed vs denied contracts

- **Big Loop requested** (`@BIGLOOP` exists):
  - at minimum: `runs/<run_id>/proposal.md`
- **Big Loop allowed** (`runs/<run_id>/trigger.md` shows `allowed: true`):
  - must include:
    - `proposal.md` → `review.md` → `meta_patch.md` → `delta.md` → `changelog.md`
- **Big Loop denied** (`allowed: false`):
  - `proposal.md` must contain `status: DENIED`
  - other OpenSpec files are optional (empty shells are recommended for audit)

### 5.3 Applying changes

`meta_patch.md` is a per-file action list. Apply those changes to sources of truth (e.g. `specs/`, `prompts/`, `notes/permanent/`).

After applying: run 1–2 regression runs (prefer `spec.golden_cases`).

---

## 6. Writing a SPEC / writing a Case (minimum viable)

### 6.1 SPEC minimum fields

See `specs/SCHEMA.md`. At minimum:
- `goal` / `audience`
- `constraints` (hard constraints)
- `deliverable_format` (required structure)
- `tone`
- `evaluation_rubric` (recommended: include `reasoning_alignment`)
- `rule_table` (executable rules)
- `checklist` (verifiable checks)
- `case_schema` (case field definitions)

### 6.2 Why cases exist

Cases:
- provide stable facts/material to Group1 (e.g. proof points, banned words)
- anchor repeatable evaluation for Group2
- serve as regressions (`golden_cases`)

Example: `cases/example_copywriting/case_001.md`

---

## 7. Notes (three layers + promotions)

- `notes/inspiration/`: fast observations and leads
- `notes/thinking/`: diagnosis, attribution hypotheses, directional recommendations (no deliverables)
- `notes/permanent/`: controlled permanent knowledge units (master + Big Loop required)
- `notes/_promotions/`: promotion records

Permanent notes must follow “Feynman + BEE (Breakdown→Explain→Examples→Evaluate)” and include explicit backwrite steps into spec/prompt.

---

## 8. CLI (check / scan / init)

Entrypoint: `bin/prompt-flywheel`

```bash
bin/prompt-flywheel check
bin/prompt-flywheel check-run 0001_demo
bin/prompt-flywheel scan-run 0002_your_run --patch-kanban
bin/prompt-flywheel init-run 0003_your_run --from 0001_demo
bin/prompt-flywheel clean-bak
bin/prompt-flywheel clean-bak --apply
```

Tip:
- If `python` is unavailable, set: `PYTHON=/path/to/python bin/prompt-flywheel ...`

---

## 9. FAQ

### Q1: Why are there many `*.bak.*` files?

Utilities like `scan-run` back up non-empty files before overwriting (audit/rollback).  
Use `bin/prompt-flywheel clean-bak` (dry-run by default) to review/clean.

### Q2: I added `@BIGLOOP`, why didn’t the Big Loop run?

`@BIGLOOP` only requests it. You still need:
- verified master in `auth.md`
- `trigger.md` showing `allowed: true`
- then run Group3 to produce the OpenSpec artifacts.

### Q3: Is `.auth/master_pass.sha256` a real security mechanism?

No—this is a lightweight in-repo governance gate, not production-grade security. Replace the DEMO hash for real use and never commit plaintext passwords.

---

## 10. Further reading

- Onboarding: `docs/START_HERE.md`
- Workflow overview: `docs/WORKFLOWS.md`
- Glossary: `docs/GLOSSARY.md`
- Run checklist: `tools/check_runlist.md`
- Case → spec growth checklist: `tools/merge_cases_into_spec.md`

