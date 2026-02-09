# SPEC Schema（最小可用）

SPEC 是“可执行的规范”。它必须足够具体，能指导 Group1 产出交付物，并能被 Group2 可重复评估。

---

## 必须字段（字段级定义）

### goal
- 类型：string
- 含义：这份交付要达成什么目标

### audience
- 类型：string
- 含义：读者是谁（角色/层级/语境）

### constraints
- 类型：list[string]
- 含义：硬约束（禁用、长度、合规、素材来源等）

### deliverable_format
- 类型：string 或 markdown block
- 含义：交付物格式（标题数、段落数、是否含 CTA 等）

### tone
- 类型：list[string] 或 string
- 含义：语气、风格、禁用风格

### evaluation_rubric
- 类型：结构化块
- 含义：评分维度、权重、通过标准（PASS threshold）
- 建议包含“过程对齐（reasoning_alignment）”维度（20–40% 权重）

### rule_table
- 类型：markdown table
- 字段：`rule_id / description / applies_to / examples / counterexamples`

### checklist
- 类型：list[object]
- 字段：
  - id
  - check
  - severity: LOW | MEDIUM | HIGH | CRITICAL
  - how_to_verify

### case_schema
- 类型：结构化块（字段定义）
- 含义：case 文件必须包含哪些字段，方便抽取与回归

---

## 建议字段（用于长期演进）

### spec_version
- 类型：string
- 含义：规范版本（例如 `0.3` 或 `2026.02.09`）

### spec_split_triggers
- 类型：list[string]
- 含义：何时需要把 spec 分裂成子 spec（避免一份 spec 过大/互相冲突）

### golden_cases
- 类型：list[path]
- 含义：最小回归集（cases 路径列表）

---

## 示例块（可复制）

```yaml
spec_version: "0.1"
goal: "为新产品写一段登陆页文案，提高试用转化"
audience: "中小团队的产品负责人"
constraints:
  - "不得虚假承诺"
  - "必须包含 CTA"
deliverable_format: |
  1) 标题（≤12字）
  2) 副标题（≤24字）
  3) 3 条卖点（每条 ≤18字）
  4) CTA（1 行）
tone:
  - "清晰"
  - "克制"

evaluation_rubric:
  pass_threshold: 80
  dimensions:
    - id: clarity
      weight: 25
      pass_criteria: "读者 10 秒内能懂"
    - id: reasoning_alignment
      weight: 30
      pass_criteria: "reasoning 对齐 rule_table/checklist"

rule_table: |
  | rule_id | description | applies_to | examples | counterexamples |
  |---|---|---|---|---|
  | R-001 | 标题必须点出核心收益 | 标题 | “3分钟搭建周报” | “最好用的周报工具” |

checklist:
  - id: C-001
    check: "是否包含明确 CTA"
    severity: HIGH
    how_to_verify: "搜索是否出现‘立即/免费/开始’等动作词并指向下一步"

case_schema: |
  - product_name (string)
  - target_user (string)
  - key_benefits (list[string])
  - proof_points (list[string])
  - banned_words (list[string])

spec_split_triggers:
  - "rule_table 出现互相冲突的规则"
  - "新增 3 个以上互不相干的交付渠道"

golden_cases:
  - "cases/example_copywriting/case_001.md"
```
