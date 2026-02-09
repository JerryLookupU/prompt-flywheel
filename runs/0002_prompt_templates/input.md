# Run 0002 — Input（Prompt Templates Upgrade）

这是一次“系统维护型 run”，目标是升级三组母模板的结构/约束，并补齐中英双语版本，便于团队协作与对外提交。

## 目标

- 优化：`prompts/_groups/group1_execution.md`
- 优化：`prompts/_groups/group2_critique.md`
- 优化：`prompts/_groups/group3_meta.md`
- 新增英文版：`prompts/_groups/*.en.md`

## 约束

- Group2/Group3 模板不得包含任何看板模板/列名/状态机内容（只允许 Group1 模板包含）。
- 大循环修改 `prompts/` 必须留下 proposal→review→apply（meta_patch）→delta→changelog 证据链。

## 触发与授权（DEMO ONLY）

@BIGLOOP
我的密码是: demo_master_0000
