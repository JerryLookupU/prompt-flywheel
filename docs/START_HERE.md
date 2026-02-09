# START HERE（从零跑通第 1 轮）

这是一套“无上下文也能跑”的 Prompt 飞轮仓库。你只需要按**文件契约**填内容，然后让 Codex 按三组母模板执行即可。

完整说明书：
- 中文：`docs/MANUAL.md`
- English: `docs/MANUAL.en.md`

---

## 你只需要记住 3 件事

1) 真理源只有：`specs/` 与 `prompts/`（`runs/` 只是记录）
2) 任何输出必须写文件（不要只在对话里给）
3) 想改 prompt/spec/永久笔记：必须 master + 大循环（OpenSpec）

---

## 第 1 步：选一个 SPEC

Demo 直接用：
- `specs/example_copywriting/spec.md`

---

## 第 2 步：创建一个 run 目录

最省事的方式：复制 demo。

- 复制：`runs/0001_demo/` → `runs/0002_your_run/`
- 然后编辑：
  - `runs/0002_your_run/input.md`
  - `runs/0002_your_run/kanban.md`（先用空板模板）

可选（脚本化初始化，减少漏项）：

- 初始化 run：`bin/prompt-flywheel init-run 0002_your_run`
- 扫描授权与触发（写出 `auth.md` / `trigger.md`，并可自动插入 BL-001 卡）：`bin/prompt-flywheel scan-run 0002_your_run --patch-kanban`
- 仓库自检（发布/提交前建议跑一次）：`bin/prompt-flywheel check`

---

## 第 3 步：写 input.md（建议引用 case）

- 可直接引用：`cases/example_copywriting/case_001.md`
- 或按 spec 的 `case_schema` 自己写一份新 case

---

## 第 4 步：跑小循环（Group1 → Group2）

1) 用 Group1 模板执行：`prompts/_groups/group1_execution.md`
   - 输入：`spec.md + input.md + kanban.md`
   - 输出（必须落文件）：
     - `output.md`
     - `reasoning.md`
     - 更新后的 `kanban.md`
     - （推荐）`context_pack.md`
     - （可选）`notes/inspiration/*.md`

2) 用 Group2 模板评估：`prompts/_groups/group2_critique.md`
   - 输入：`spec.md + input.md + output.md + reasoning.md`
   - 输出：`critique.md`

---

## 第 5 步：PASS / FAIL 分流

- PASS：本轮 run 结束。
- FAIL：优先把缺失信息补到 `input.md`，或让 Group1 把问题写入 `kanban.md` 的等待列，然后重跑 Group1→Group2。

---

## 第 6 步：从任何节点进入大循环（需要 master）

当你要改 `specs/`、`prompts/` 或 `notes/permanent/`：

1) 触发：在 `runs/<run_id>/` 任意文件写 `@BIGLOOP`
2) 授权：在 `runs/<run_id>/` 任意文件写（只此一种入口）：

   ```
   我的密码是: <你的密码>
   ```

3) 跑一次 Group1：它会扫描并写出 `auth.md` 与 `trigger.md`
4) 跑 Group3：`prompts/_groups/group3_meta.md`
   - 产物：`proposal.md → review.md → meta_patch.md → delta.md → changelog.md`
5) 按 `meta_patch.md` 修改真理源文件（spec/prompt/永久笔记）
6) 跑 1–2 个回归 run 验证（优先复用 `cases/`）

---

## 笔记怎么用（Zettelkasten + 费曼 + BEE）

- 运行中想到的线索：写到 `notes/inspiration/`
- 对问题的结构化诊断：写到 `notes/thinking/`
- 想沉淀成可复用规则：走大循环，把内容晋升为 `notes/permanent/`（受控资产）并回写到 spec/prompt。
