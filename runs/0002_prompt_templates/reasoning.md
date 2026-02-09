# Reasoning — Run 0002（System Maintenance）

## MVP path

1) 先升级中文模板：让结构一致、约束更硬、可直接执行
2) 在中文稳定后做等价翻译：生成英文版，避免约束丢失
3) 终检：确保 Group2/Group3 模板不包含任何看板列名/模板

---

## 执行日志

- 目标文件：三组母模板（ZH）+ 三份英文版（EN）
- 变更范围：prompt_only
- 风险控制：限制为 6 个文件；不触碰 specs/ 与 notes/permanent/

---

## 关键取舍

- 英文版保留固定关键词 `@BIGLOOP` 与 `我的密码是:`：保证触发/授权机制跨语言一致。
- 只在 Group1 模板中出现看板列名与模板；Group2/3 只允许“读 kanban 了解缺口”，禁止复述。
