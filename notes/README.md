# Notes（笔记系统）

这是一个 Zettelkasten 风格的三层笔记系统，用于把 run 中的经验逐步沉淀为可复用知识，并最终回写到 `specs/` 与 `prompts/`。

---

## 三类笔记

1) `notes/inspiration/`（灵感笔记）
   - 低成本捕捉：观察、线索、好句式、反复出现的问题
   - 允许不完整、不严谨

2) `notes/thinking/`（思维笔记）
   - 用来做诊断、归因假设与方向性建议
   - 禁止写业务交付成品

3) `notes/permanent/`（永久笔记，受控资产）
   - 可复用知识单元，必须使用“费曼 + BEE（Breakdown→Explain→Examples→Evaluate）”结构
   - **仅 master 可新增/修改**，且必须走大循环并有 `delta.md + changelog.md` 证据链

Promotion record：`notes/_promotions/`
- 记录 inspiration/thinking 晋升为 permanent 的链路与证据

---

## 命名约定（最小）

- Inspiration：`I-YYYYMMDD-###_<slug>.md`
- Thinking：`T-YYYYMMDD-###_<slug>.md`
- Permanent：`P-####_<slug>.md`（编号递增）
- Promotion：`PR-YYYYMMDD-###_<slug>.md`

---

## 模板

- `notes/_templates/` 下提供 4 个模板：inspiration / thinking / permanent / promotion_record。

---

## 回写原则

永久笔记不是终点：它必须明确说明如何回写到：

- `specs/<spec>/spec.md`（rule_table/checklist/rubric）
- 或 `prompts/_groups/`（执行/评估/进化流程规则）

回写属于受控变更，必须走大循环。
