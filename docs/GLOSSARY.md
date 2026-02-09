# GLOSSARY（术语表）

---

## 小循环（Business Loop）

以**交付业务产物**为目的的闭环：

- Group1 执行：产出 `output.md` + `reasoning.md` 并更新看板
- Group2 评估：产出 `critique.md`（PASS/FAIL + 归因 + 建议方向）
- FAIL 时先补信息再重跑；必要时进入大循环

---

## 大循环（Big Loop / OpenSpec Loop）

以**优化 prompt/spec/workflow/受控知识**为目的的治理闭环（OpenSpec 风格）：

- proposal：写清要改什么、为什么、边界与回滚
- review：审风险、遗漏与副作用
- apply：给出逐文件动作清单，并把变更写成 delta + changelog

---

## 三组职责（Group1/2/3）

- Group1（执行）：交付导向；允许使用看板；必须落 `reasoning.md`；扫描触发与授权。
- Group2（评估）：只做诊断与归因；禁止生成业务交付内容。
- Group3（进化）：只改真理源与受控资产；非 master 必须拒绝执行。

---

## Kanban 任务卡字段

每张任务卡的最小字段集：

- `id`：唯一标识
- `title`：任务名
- `status`：任务状态（四列看板的其中一列）
- `acceptance_criteria`：完成标准
- `inputs`：需要读取哪些文件/素材
- `dependencies`：依赖哪些任务/文件
- `risk`：风险点
- `next_action`：下一步动作
- `output_slot`：产物写入哪个文件
- `trigger_keywords`：触发词（可选，如 `@BIGLOOP`）

---

## OpenSpec（proposal/review/apply/delta/changelog）

本系统把“改动”当作可审计的对象：

- `proposal.md`：提出要改什么
- `review.md`：评审风险
- `meta_patch.md`：具体修改动作（逐文件逐条）
- `delta.md`：为什么改、影响、如何回滚
- `changelog.md`：追加一条版本日志

---

## Notes 三层 + Promotion record

- inspiration：灵感笔记，记录线索与观察
- thinking：思维笔记，记录诊断、归因假设与建议方向
- permanent：永久笔记，受控知识单元（可复用、可回写）
- promotion record：记录从 inspiration/thinking 晋升为 permanent 的证据链

---

## 费曼 + BEE（本系统内的定义）

- 费曼：用最朴素的话解释概念，暴露你真正理解的缺口。
- BEE：把永久笔记写成可复用单元：
  - Breakdown：拆解组成部分
  - Explain：用白话解释
  - Examples：给出正例/反例
  - Evaluate：给出验证方法与失败模式

永久笔记还必须包含：如何把知识**回写到 spec/prompt**，变成可执行规则。
