# Prompt-Skill-Flywheel Specification

> 参考 b3ehive 的“可执行规格”写法：把流程、输入输出与成功标准写死到文件契约中。

---

## 1. Purpose

用最小的、可持续迭代的仓库结构，实现：

- **三角解耦**：执行（交付）/ 评估（诊断）/ 进化（治理）
- **小循环**：稳定产出业务交付物
- **大循环**：在受控权限下演进 prompt/spec/workflow/受控知识
- **文件化状态机**：每一步输入/输出都落到固定文件槽位

---

## 2. Inputs / Outputs

### Inputs（真理源）
- `specs/<spec_name>/spec.md`
- `prompts/_groups/*.md`

### Inputs（运行态）
- `runs/<run_id>/input.md`
- `runs/<run_id>/kanban.md`
- （可选）`runs/<run_id>/context_pack.md`

### Outputs（小循环）
- `runs/<run_id>/output.md`
- `runs/<run_id>/reasoning.md`
- `runs/<run_id>/critique.md`

### Outputs（大循环，OpenSpec）
- `runs/<run_id>/proposal.md`
- `runs/<run_id>/review.md`
- `runs/<run_id>/meta_patch.md`
- `runs/<run_id>/delta.md`
- `runs/<run_id>/changelog.md`

---

## 3. Permission Model

- 进入 master 的唯一入口：`我的密码是: <password>`
- 校验：`SHA256(password)` 与 `.auth/master_pass.sha256` 全等
- 作用域：只对当前 run 生效（结果写入 `runs/<run_id>/auth.md`）
- 大循环进入条件：`auth.md` 为 master 且出现 `@BIGLOOP`（落 `trigger.md`）

---

## 4. Workflow（High Level）

```text
小循环:
  spec + input + kanban
    -> Group1(执行) -> output + reasoning + 更新 kanban (+ notes/inspiration)
    -> Group2(评估) -> critique (+ notes/thinking)
    -> PASS 结束 / FAIL 补信息后重跑

大循环:
  触发 @BIGLOOP + master
    -> Group3(进化) proposal -> review -> apply(meta_patch) -> delta -> changelog
    -> 回归 runs
```

---

## 5. Success Criteria

```yaml
assertions:
  - specs/ 与 prompts/ 是真理源（runs 不定义规则）
  - 小循环产物齐全：output.md + reasoning.md + critique.md
  - 大循环产物齐全：proposal.md + review.md + meta_patch.md + delta.md + changelog.md
  - Group2 不产出业务交付内容
  - Group3 仅在 master 下改动受控资产，并写证据链
  - runs/0001_demo 同时包含一套小循环与一套大循环示例
```
