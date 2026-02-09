# Kanban — Run 0002

> 四列固定：TODO / WAIT / LATER / DONE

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
- id: T-001
  title: 重构三组母模板的结构与硬约束
  status: TODO
  mvp: true
  acceptance_criteria: "三组模板更结构化、更可执行；边界更清晰；不引入越界内容"
  inputs: ["prompts/_groups/*.md", "AGENTS.md"]
  dependencies: []
  risk: "模板过长导致执行负担；约束冲突"
  next_action: "统一结构：Role/IO/Hard Rules/Procedure/Output Contract"
  output_slot: "prompts/_groups/group*_*.md"
  trigger_keywords: []

- id: T-002
  title: 补齐英文版（en）模板
  status: TODO
  mvp: true
  acceptance_criteria: "新增 group1/group2/group3 的英文版，语义一致且约束不丢失"
  inputs: ["prompts/_groups/group*_*.md"]
  dependencies: ["T-001"]
  risk: "翻译漂移/关键约束丢失"
  next_action: "先锁定中文版本，再做等价翻译"
  output_slot: "prompts/_groups/*.en.md"
  trigger_keywords: []

- id: BL-001
  title: 进入一轮大循环（prompt_only）
  status: TODO
  mvp: false
  acceptance_criteria: "proposal/review/meta_patch/delta/changelog 齐全，变更可回滚"
  inputs: ["runs/0002_prompt_templates/input.md"]
  dependencies: ["auth.md", "trigger.md"]
  risk: "权限不足被拒绝"
  next_action: "由 Group3 执行"
  output_slot: "runs/0002_prompt_templates/proposal.md"
  trigger_keywords: ["@BIGLOOP"]

### WAIT

### LATER
- id: T-003
  title: 为 business prompts 增加示例模板
  status: LATER
  mvp: false
  acceptance_criteria: "增加一个可复用的 business prompt 示例（可选）"
  inputs: ["prompts/business/README.md"]
  dependencies: ["T-001"]
  risk: "偏离本轮目标"
  next_action: "先完成三组模板与双语"
  output_slot: "prompts/business/*.md"
  trigger_keywords: []

### DONE
- id: T-000
  title: 确认约束与输出槽位
  status: DONE
  mvp: true
  acceptance_criteria: "明确本轮只改 prompts，并留下证据链"
  inputs: ["runs/0002_prompt_templates/input.md"]
  dependencies: []
  risk: "遗漏证据链文件"
  next_action: "开始 proposal"
  output_slot: "runs/0002_prompt_templates/proposal.md"
  trigger_keywords: []
