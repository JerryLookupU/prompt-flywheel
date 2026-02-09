# Notes Schema（最小可用）

为了让笔记能被检索、晋升与回写，本仓库建议所有笔记使用统一的最小元数据 + 固定小节。

---

## 通用元数据（建议 YAML 头）

```yaml
id: I-20260209-001
type: inspiration | thinking | permanent | promotion_record
title: "一句话标题"
created: "2026-02-09"
status: draft | active | deprecated
related_runs:
  - "runs/0001_demo"
related_specs:
  - "specs/example_copywriting/spec.md"
tags: [spec-gap, social-proof]
sources:
  - "cases/example_copywriting/case_001.md"
```

---

## Inspiration Note（灵感笔记）

目标：记录线索，避免遗忘。

必须小节：
- 观察（发生了什么）
- 证据（引用哪次 run/case/spec）
- 价值（为什么值得处理）
- 下一步（是否晋升为 thinking）

---

## Thinking Note（思维笔记）

目标：诊断与归因假设（不输出业务成品）。

必须小节：
- 问题定义
- 证据
- 归因假设（可用与 critique 一致的分类）
- 建议方向（不写成品）
- 实验/回归计划

---

## Permanent Note（永久笔记，受控资产）

目标：把经验写成可复用知识单元，并能回写到 spec/prompt。

必须结构：费曼 + BEE
- Breakdown：拆分组成
- Explain：白话解释
- Examples：正例/反例
- Evaluate：验证方法、失败模式
- Backwrite：如何回写到 spec/prompt（具体到 rule_id/checklist_id 或 prompt 段落）

约束：
- 仅 master 可新增/修改
- 必须对应某次大循环：有 proposal/review/meta_patch/delta/changelog 证据链

---

## Promotion Record（晋升记录）

目标：把“从灵感到永久”的链路可审计地记录下来。

必须字段：
- from_notes（列表）
- to_note
- authorized（true/false）
- run_id + auth_ref + trigger_ref
- governance_evidence（proposal/review/meta_patch/delta/changelog）
- decision_rationale
- backwrite_summary（回写了什么）
