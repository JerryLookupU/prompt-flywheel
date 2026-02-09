status: REVIEWED

reviewer_notes:
  - risk: "模板变长导致执行负担上升"
    mitigation: "用清晰分段与‘必须/推荐’分层；限制一次大循环最多改 3 个文件（本轮作为一次性初始化例外后续遵守）"

  - risk: "中英版本语义漂移（约束丢失或变弱）"
    mitigation: "逐段对照翻译；保留固定触发短语 `@BIGLOOP` 与 `我的密码是:`"

  - risk: "Group2/3 不小心包含看板列名/模板"
    mitigation: "自检使用全文搜索关键字；将看板内容只放入 Group1 模板"

compatibility:
  - "不改变 runs 文件槽位与目录结构"
  - "不改变 master/trigger 机制"
