# Kanban — Run 0001 Demo

> 注意：任务看板只允许在 Group1 使用。四列固定：TODO / WAIT / LATER / DONE

---

## 空板模板（复制用）

### TODO
- id:
  title:
  status: TODO
  mvp: false
  acceptance_criteria:
  inputs: []
  dependencies: []
  risk:
  next_action:
  output_slot:
  trigger_keywords: []

### WAIT

### LATER

### DONE

---

## 当前看板（运行后）

### TODO
- id: T-002
  title: 生成首版文案（按 deliverable_format）
  status: TODO
  mvp: true
  acceptance_criteria: "产出 output.md，满足结构、语气、CTA、禁用词与合规约束"
  inputs: ["spec.md", "input.md", "case_001.md"]
  dependencies: ["T-001"]
  risk: "卖点可能空泛/CTA 不够低摩擦"
  next_action: "按 rule_table 逐条落地：先写骨架再填内容"
  output_slot: "runs/0001_demo/output.md"
  trigger_keywords: []

- id: BL-001
  title: 进入一轮大循环（proposal→review→apply）
  status: TODO
  mvp: false
  acceptance_criteria: "生成 proposal/review/meta_patch/delta/changelog，且变更落地到 specs/notes"
  inputs: ["runs/0001_demo/critique.md", "spec.md"]
  dependencies: ["auth.md", "trigger.md"]
  risk: "权限不足将被拒绝"
  next_action: "由 Group3 执行"
  output_slot: "runs/0001_demo/proposal.md"
  trigger_keywords: ["@BIGLOOP"]

### WAIT

### LATER
- id: T-003
  title: 增加更多文案变体（不同 CTA/不同语气）
  status: LATER
  mvp: false
  acceptance_criteria: "至少 2 个变体，且都通过 rubric"
  inputs: ["output.md"]
  dependencies: ["T-002"]
  risk: "影响 MVP 交付节奏"
  next_action: "先通过一次再说"
  output_slot: "runs/0001_demo/output_variants.md"
  trigger_keywords: []

### DONE
- id: T-001
  title: 读取 spec 与 case，提取硬约束与素材
  status: DONE
  mvp: true
  acceptance_criteria: "列出禁用词、必须段落、证明点、语气要求"
  inputs: ["spec.md", "case_001.md"]
  dependencies: []
  risk: "漏掉禁用词或证明点口径"
  next_action: "整理成执行清单写入 reasoning.md"
  output_slot: "runs/0001_demo/reasoning.md#inputs_summary"
  trigger_keywords: []
