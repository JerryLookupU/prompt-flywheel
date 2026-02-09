# Meta Patch — Apply Plan（Run 0002）

目标：prompt_only；升级三组模板（中文），并新增英文版。

---

## Patch Actions

1) Edit: `prompts/_groups/group1_execution.md`
   - 强化：硬规则（真理源/文件落地/越界禁止/缺信息不猜）
   - 增补：触发扫描与控制面文件（auth/trigger）的固定格式
   - 增补：Context Pack 写法与终检清单
   - 保留：看板列名与 schema（仅此组允许）

2) Edit: `prompts/_groups/group2_critique.md`
   - 强化：禁止生成交付物的边界
   - 增补：评估步骤与可选 scorecard
   - 强化：禁止复述任何看板模板/列名/状态机

3) Edit: `prompts/_groups/group3_meta.md`
   - 强化：权限门禁（不满足则 DENIED）
   - 增补：变更范围限制（最多 3 个文件）
   - 增补：OpenSpec 证据链输出契约与受控永久笔记规则

4) Add: `prompts/_groups/group1_execution.en.md`
5) Add: `prompts/_groups/group2_critique.en.md`
6) Add: `prompts/_groups/group3_meta.en.md`

---

## Notes

- 本轮不修改 `specs/` 与 `notes/permanent/`。
