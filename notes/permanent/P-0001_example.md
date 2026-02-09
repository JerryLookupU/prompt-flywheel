# P-0001 — 社会证明：用 proof_points 写得克制又具体（示例）

```yaml
id: P-0001
type: permanent
title: "社会证明在有 proof_points 时应优先引用（保守口径）"
created: "2026-02-09"
status: active
controlled_asset: true
related_runs:
  - "runs/0001_demo"
related_specs:
  - "specs/example_copywriting/spec.md"
tags: [copywriting, social-proof, proof-points]
sources:
  - "cases/example_copywriting/case_001.md"
  - "runs/0001_demo/critique.md"
  - "notes/_promotions/PR-20260209-001_example.md"
```

> 受控资产：仅 master 可新增/修改；必须有对应大循环证据链（proposal/review/meta_patch/delta/changelog）。

---

## Feynman（一句话先讲清）

当用户给了可用的事实数据（proof_points）时，社会证明要**优先引用这些事实**，再用保守口径把它说“具体但不夸张”。

---

## BEE

### Breakdown（拆解）

- proof_points：输入里提供的可核对事实（样本量、时间窗口、指标、来源口径）。
- 社会证明：用“别人/数据/反馈”降低读者的不确定感。
- 保守口径：不放大，不外推，不把相关当因果；必要时注明“口径/范围”。
- 无数据场景：允许使用用户反馈，但要避免伪造权威。

### Explain（白话解释）

- 读者信不信，很大程度取决于你给的证明“能不能被问住”。
- 有输入数据却不用，常见原因是怕显得硬；但真正的解决方案不是把它写空，而是把它写得克制：
  - 把范围说小（小范围内测/部分用户）
  - 把口径说清（自报/记录/混合）
  - 不做夸张结论（不把 +18% 说成“彻底变专注”）

### Examples（正例 / 反例）

**正例（有 proof_points）**
- “小范围内测（50 人）中，14 天后平均每日专注时长提升约 18%（自报+记录混合，口径以实际为准）。”
- “部分用户反馈：更容易开始任务，且被打断次数更少（以个人使用记录为准）。”

**反例（常见失败）**
- “多数人专注力提升 200%。”（编造+夸张）
- “被权威机构认证。”（无来源硬造背书）
- “我们让你立刻变自律。”（绝对化承诺）

### Evaluate（验证 / 失败模式）

- 如何验证：
  1) 把社会证明段落中的数字/样本/机构名逐字对照 input/case 的 proof_points
  2) 检查是否出现外推词：全部/一定/立刻/彻底/永久
  3) 检查是否注明口径与范围（缺少则降低可信度）

- 常见失败：
  - 只写“用户反馈”导致太虚，读者无法判断真实性
  - 引用数字但把结论写大（相关→因果、局部→普遍）
  - 没写口径，导致后续评估争议

---

## Backwrite（回写到 specs/prompts 的步骤）

1) 回写 spec.rule_table
   - 加一条规则：当输入提供 proof_points 时，社会证明优先引用，并注明口径/样本/来源类型（保守措辞）。

2) 回写 spec.checklist
   - 加一个检查项：社会证明不得编造未提供的数字或权威背书；引用必须可核对。

3) 回归验证
   - 用带 proof_points 的 case 跑 1 次回归
   - 再准备一个无 proof_points 的 case 跑 1 次回归，确保仍可通过
