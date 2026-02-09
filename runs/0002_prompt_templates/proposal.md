status: PROPOSED
change_scope: prompt_only
decision: micro_tune

title: "升级三组母模板结构，并补齐中英双语版本"

why:
  - statement: "当前三组模板虽可用，但缺少更强的步骤化约束与跨语言版本，会影响团队协作与可持续迭代。"
    evidence:
      - file: runs/0002_prompt_templates/input.md
        ref: "目标 + 约束"

expected_impact:
  - "Group1 更稳定地产出可评估的 output/reasoning/context_pack"
  - "Group2 更严格地约束‘不产出交付物’，输出更结构化"
  - "Group3 的权限门禁与变更范围限制更清晰"
  - "新增英文版，便于对外提交与跨语言协作"

boundaries:
  - "本轮不修改任何 specs/"
  - "本轮不新增/修改 notes/permanent/"
  - "本轮不引入新的看板机制（只重构模板表达）"

rollback_hint:
  - "若新模板过长或影响执行效率：回滚到 .bak 备份版本（同名文件 .bak.<timestamp>）。"

regression_plan:
  - "用 runs/0001_demo 回放：确认三组模板的输出槽位不变、约束不冲突"
  - "新开一个 runs/0003 回放：仅替换使用英文模板，验证输出结构一致"
