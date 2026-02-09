---
id: PN-0001-feynman-bee-zk
type: permanent
status: approved
created_at: 2026-02-09T00:00:00Z
source:
  kind: internal
  ref: "Prompt 飞轮仓库架构"
links:
  - docs/WORKFLOWS.md
  - specs/SCHEMA.md
tags: [zettelkasten, feynman, bee, governance, metaspec]
controlled_asset: true
---

# PN-0001：用 Feynman + BEE 实现“可验证的 Zettelkasten”，并接入 SPEC 飞轮

## Breakdown（原子观点）
1. **IN/TN/PN 三层笔记**让“经验 → 规则”有可追溯路径，而不是直接把灵感塞进 SPEC。
2. **费曼式解释**迫使概念可被复述，暴露理解漏洞，从而让规则更清晰、更可执行。（参考：Feynman Technique 的常见 4 步框架）
3. **BEE（Breakdown→Explain→Examples→Evaluate）**把“知识”变成“可验证的操作单元”，能对齐 SPEC 的 rule_table/checklist。
4. **治理**：只有 PN 可以长期引用；PN/Spec/Prompt 都是受控资产（需要 master + delta）。

## Explain（费曼式解释：讲给小白听）
把笔记想成三种盒子：
- 灵感笔记 IN：像随手便签，先别管对不对，先抓住。
- 思维笔记 TN：像草稿纸，把便签串起来，想清楚“为什么”和“怎么验证”。
- 永久笔记 PN：像说明书里的一个小章节——它必须清楚、能复用、别人拿去也能照做。

BEE 就是保证“说明书可用”的四步：
- 拆开：别一条笔记塞十个观点
- 解释：用普通人能懂的话说清楚
- 例子：给正例和反例，避免误用
- 验证：告诉别人怎么检查它是否被遵守

## Examples（例子/反例）
### 正例
- PN 里写：“如果输入提供 proof_points，则社会证明优先引用，并注明口径”
- 同时给出句子模板 + 核对方法（来自 checklist）

### 反例
- 只有一句“要写得更可信”——无法执行、无法评估、无法复用

## Evaluate（自测/验证）
- 自测题 1：这条 PN 是否只包含一个可复用观点？（是/否）
- 自测题 2：有没有例子 + 反例？（有/无）
- 自测题 3：能否把验证步骤落到 checklist？（能/不能）
- 回归验证：随机抽 2 个旧 run，检查引用该 PN 后 PASS 率是否提升

