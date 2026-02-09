# Check Runlist（runs 目录自检清单）

目标：确保 `runs/` 作为运行记录目录是**完整、可审计、可回放**的。

可选（脚本化自检）：  
`bin/prompt-flywheel check`（仓库级） / `bin/prompt-flywheel check-run <run_id>`（单 run）

---

## 1) 目录与命名

- [ ] `runs/` 下每个 run 目录名可排序（建议 `0001_xxx`）
- [ ] `runs/README.md` 存在且说明“runs 不是规则源”

---

## 2) 小循环最小文件集（必须）

对每个 `runs/<id>/`：

- [ ] `input.md` 存在
- [ ] `kanban.md` 存在
- [ ] `output.md` 存在
- [ ] `reasoning.md` 存在
- [ ] `critique.md` 存在

---

## 3) 控制面文件（建议始终存在）

- [ ] `auth.md` 存在（即使是 user 也要写 mode/verified=false）
- [ ] `trigger.md` 存在（即使未触发，也要写 trigger_type: NONE）
- [ ] `context_pack.md` 存在（用于记录实际装载的 spec/notes）

---

## 4) 大循环文件集（仅当触发 @BIGLOOP 时必须齐全）

判断是否触发：
- [ ] run 目录（排除控制面文件 `auth.md` / `trigger.md`）存在 `@BIGLOOP`
- [ ] 且 `runs/<id>/trigger.md` 与实际内容一致（建议先跑 `bin/prompt-flywheel scan-run <run_id>`）

若触发（请求进入大循环）：
- [ ] `proposal.md` 存在

若 `runs/<id>/trigger.md` 显示 `allowed: true`（已允许进入大循环）：
- [ ] `review.md` 存在
- [ ] `meta_patch.md` 存在
- [ ] `delta.md` 存在
- [ ] `changelog.md` 存在（append-only）

若 `allowed: false`（未允许，必须拒绝）：
- [ ] `proposal.md` 顶部标记 `status: DENIED`
- [ ] 其余 OpenSpec 文件可选（建议写空壳以留下“未执行”的审计记录）

---

## 5) 规则一致性提醒

- [ ] 任何规范性规则只允许存在于 `specs/` 与 `prompts/`（runs 仅记录当时产物）
- [ ] 若 runs 中出现“新规则”，必须在同一轮大循环里把它回写到 specs/prompts，并在 delta/changelog 留证据
