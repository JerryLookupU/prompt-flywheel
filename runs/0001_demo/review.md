status: REVIEWED

reviewer_notes:
  - risk: "过度强调数据，导致语气变硬或不适用于无数据输入"
    mitigation: "规则写成‘若提供则优先’，并要求保守口径；无数据场景允许用户反馈。"

  - risk: "执行时伪造数据"
    mitigation: "checklist 增加：不得编造未提供的数据点与权威背书。"

  - omission: "需要给出可复制的句式模板（含口径/范围）"
    action: "在 rule_table 的 examples/counterexamples 中补一条模板句。"

compatibility:
  - "对旧 case：若无 proof_points，不受影响（仍可用用户反馈式社会证明）"

regression_coverage:
  - "case_001（有 proof_points）"
  - "新增无 proof_points case（待补）"
