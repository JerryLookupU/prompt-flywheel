status: PROPOSED
change_scope: spec_only

title: "固化社会证明的素材优先级：proof_points 优先（并防止编造）"

why:
  - evidence:
      run: "0001_demo"
      critique_issue: "ISSUE-001"
    statement: "当 case 提供 proof_points 时，如果 spec 不明确‘优先引用 + 口径写法’，执行一致性会依赖个体经验。"

expected_impact:
  - "社会证明段落更具体、更可验证，提升 benefit_specificity"
  - "降低后续 runs 中反复提醒成本"

boundaries:
  - "不改变 deliverable_format 的段落数量"
  - "不引入强制量化：无 proof_points 时仍允许用户反馈式表述"
  - "不修改三组边界规则"

rollback_hint:
  - "若回归发现导致语气变硬或无数据 case 难以通过：撤回新增 rule/check 并回退 spec_version。"

regression_plan:
  - "回放 case_001：检查社会证明是否稳定引用 proof_points 并保持保守口径"
  - "准备一个无 proof_points 的 case：验证仍可 PASS"
