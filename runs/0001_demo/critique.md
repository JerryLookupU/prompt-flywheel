result: PASS
summary: >
  文案结构完整、语气克制、CTA 清晰低摩擦，整体满足通过标准；但社会证明仍可更具体。

issues:
  - id: ISSUE-001
    severity: LOW
    description: "社会证明只用了‘用户反馈’，没有利用 case 中提供的 18% 数据点；可信度仍可更具体（保持保守表述）。"
    evidence:
      - file: runs/0001_demo/output.md
        quote: "小范围内测中，不少用户反馈更容易进入专注状态"
      - file: cases/example_copywriting/case_001.md
        ref: "proof_points: 平均每日专注时长提升 18%"
    impact: "不影响通过，但会影响 benefit_specificity 的上限"

attribution:
  - issue_id: ISSUE-001
    category: spec_gap
    rationale: "若没有明确素材优先级规则，执行者可能把‘保守口径’理解成‘不要提数字’，导致一致性漂移。"

recommendations:
  - direction: "在 spec 的 rule_table/checklist 中固化：当提供 proof_points 时社会证明优先引用，并增加‘不得编造’检查项。"
    why: "提高可验证性与一致性，减少后续反复提醒成本"
    scope: big_loop_candidate

# note
# 这是 demo：本 critique 用来演示如何触发大循环治理。
