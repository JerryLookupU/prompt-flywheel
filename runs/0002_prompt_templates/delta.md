# Delta — Run 0002（Prompt Templates Upgrade）

## why

- 三组模板需要更强的结构化约束与步骤化流程，降低执行漂移。
- 需要补齐英文版，便于跨语言协作与对外提交。

## impact

- 正向：
  - 提升文件槽位一致性（更可回放、可审计）
  - 强化 Group2/Group3 边界，降低越界风险
  - 提供 EN 版本，便于协作

- 风险：
  - 模板变长可能增加执行负担
  - 中英版本可能出现语义漂移

## rollback hint

- 每个被覆盖文件都已自动备份为同目录下：`<filename>.bak.<timestamp>`。
- 回滚方法：用备份文件替换当前文件，并在下一次大循环记录回滚原因。

## touched_files

- `prompts/_groups/group1_execution.md`
- `prompts/_groups/group2_critique.md`
- `prompts/_groups/group3_meta.md`
- `prompts/_groups/group1_execution.en.md`
- `prompts/_groups/group2_critique.en.md`
- `prompts/_groups/group3_meta.en.md`
