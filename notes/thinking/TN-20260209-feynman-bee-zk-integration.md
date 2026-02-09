---
id: TN-20260209-feynman-bee-zk-integration
type: thinking
status: active
created_at: 2026-02-09T00:00:00Z
source:
  kind: external
  ref: "用户提供的 META SPEC 评估文本"
links:
  - notes/permanent/PN-0001-feynman-bee-zk.md
tags: [zettelkasten, feynman, bee, metaspec, architecture]
---

# 思维笔记：把 Zettelkasten + 费曼 + BEE 融进 Prompt 飞轮

## 目标
- 让系统不仅能“交付”，还能把每次 run 的经验沉淀成可复用知识，并在必要时变成 SPEC/Prompt 规则。

## 关键映射
- “原子模块 / cards” ↔ 看板任务卡 + 永久笔记（PN）最小观点
- “动态路由” ↔ 每次 run 只装载需要的 spec 片段 + 相关 PN（用 context_pack 记录）
- “meta-constraints” ↔ constraints + checklist + master 大循环权限
- “反馈循环对 golden cases” ↔ cases + regression runs + delta/changelog
- “从成功/失败学习” ↔ critique issues + attribution → TN → PN → spec/prompt

## BEE 在这里怎么定义？
因为“bee”在不同语境可能有歧义，本仓库把 BEE 定义为：
- Breakdown → Explain → Examples → Evaluate
这样刚好与：
- 费曼（Explain + 发现漏洞）
- ZK（原子化 + 链接）
- SPEC（rule_table + checklist）
形成闭环。

## 风险
- PN 变成“第二套 spec”：治理要严格（master + delta）
- 笔记过多：需要动态路由/索引，否则上下文污染

