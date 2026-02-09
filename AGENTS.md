# Prompt Flywheel 仓库宪法（AGENTS）

目标：在“无上下文”的条件下，让 Codex 仍能通过**固定文件槽位**完成小循环交付，并在受控权限下进行可审计的大循环演进。

---

## A) Codex 工作约束（硬性）

- **真理源**：永远以 `specs/` 与 `prompts/` 为真理源；`runs/` 只记录，不当作规则源。
- **变更证据链**：每次改动 `prompt/spec/workflow/permanent-notes`，必须写 `runs/<run_id>/delta.md` 与 `runs/<run_id>/changelog.md`，并对齐 proposal→review→apply。
- **文件化输出**：任何输出必须落到仓库文件中（对应固定槽位）；禁止只在对话里口头说明。

---

## B) 三组 Prompt Group 边界（不可越界）

### Group1（执行）
- 允许：使用任务看板；产出业务交付物；更新 `kanban.md`。
- 必须：写 `reasoning.md`；扫描触发词并写 `auth.md` / `trigger.md`；可选写灵感笔记。
- 禁止：修改 `specs/`、`prompts/`、`notes/permanent/`。

### Group2（评估）
- 允许：只做诊断/归因/建议方向；输出结构化 `critique.md`；可选写思维笔记。
- 禁止：生成业务交付内容（例如最终文案/最终代码）；禁止输出“看板状态机模板”。

### Group3（进化）
- 允许：只改 `prompt/spec/workflow/notes(permanent)`；必须走 proposal→review→apply，并写 delta/changelog。
- 权限：非 master 必须拒绝执行（仍要落 `proposal.md`，`status: DENIED`）。
- 禁止：直接产出业务交付物。

---

## C) 小循环（业务循环）固定步骤（文件输入输出契约）

**输入（必须）**
- `specs/<spec_name>/spec.md`
- `runs/<run_id>/input.md`
- `runs/<run_id>/kanban.md`
- （可选）`runs/<run_id>/context_pack.md`

**Group1（执行）输出（必须写入）**
- `runs/<run_id>/output.md`（业务交付物）
- `runs/<run_id>/reasoning.md`（显性过程，可评估）
- `runs/<run_id>/kanban.md`（更新后的看板）
- （可选）`notes/inspiration/*.md`
- （条件触发）`runs/<run_id>/auth.md` / `runs/<run_id>/trigger.md`

**Group2（评估）输出（必须写入）**
- `runs/<run_id>/critique.md`（PASS/FAIL、issues、attribution、recommendations）
- （可选）`notes/thinking/*.md`

**分流规则**
- PASS：小循环结束。
- FAIL：优先补充缺失信息（写入 `input.md` 或让 Group1 把问题落到看板的“等待列”），再重跑 Group1→Group2。
- 必要时进入大循环（见 D）。

---

## D) 大循环（优化循环，OpenSpec 风格）

**触发条件（必须同时满足）**
- 在 `runs/<run_id>/` 任意文件出现 `@BIGLOOP`
- 且 `runs/<run_id>/auth.md` 表示 `mode: master` & `verified: true`

**步骤与产物（固定文件槽位）**
- propose：`runs/<run_id>/proposal.md`（要改什么/为什么/预期收益/边界/回滚）
- review：`runs/<run_id>/review.md`（风险/遗漏/副作用）
- apply：
  - `runs/<run_id>/meta_patch.md`（逐文件逐条修改动作清单）
  - `runs/<run_id>/delta.md`（why/impact/rollback hint）
  - `runs/<run_id>/changelog.md`（版本日志追加）

**回归**
- apply 之后必须跑 1–2 个回归 demo run（优先复用 `cases/` 中的 golden cases）。

---

## E) 模板迭代（cases → SPEC 生长）子循环

- 新增 `cases/*.md` 后：抽取可复用规则，更新 `spec.md` 的 `rule_table/checklist/evaluation_rubric`。
- 该更新必须走大循环治理与证据链。
- 每次 spec 生长后：必须跑 1–2 个回归 run（形成最小回归集）。

---

## F) 权限管理（必须写死）

- master 密码唯一入口：文本 `我的密码是: <password>`
- 校验：`SHA256(password) == .auth/master_pass.sha256`
- 作用域：仅当前 run 生效，写入 `runs/<run_id>/auth.md`
- 大循环进入条件：`auth.md(master)` + `trigger.md(@BIGLOOP)`
- `notes/permanent/` 属于受控资产：仅 master 可新增/修改，并要求有对应 `delta.md + changelog.md` 证据链。

---

## G) Notes（三类笔记）文件契约

- 三层笔记：
  - `notes/inspiration/`：灵感笔记（快、低成本、线索为主）
  - `notes/thinking/`：思维笔记（诊断、归因假设、建议方向）
  - `notes/permanent/`：永久笔记（受控资产，可复用知识单元）
- Promotion record：`notes/_promotions/` 记录晋升链路。
- **永久笔记必须使用“费曼 + BEE（Breakdown→Explain→Examples→Evaluate）”结构**，并包含“如何回写 spec/prompt”的步骤。
