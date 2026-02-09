# WORKFLOWS（工作流总览）

本仓库的全部流程都围绕“固定文件槽位”展开。

---

## 1) 小循环状态机（业务交付）

```text
Inputs（真理源 + 运行态）
  - specs/<spec>/spec.md
  - runs/<id>/input.md
  - runs/<id>/kanban.md
  (+ optional runs/<id>/context_pack.md)

Flow
  [Group1 执行]
    -> runs/<id>/output.md
    -> runs/<id>/reasoning.md
    -> runs/<id>/kanban.md (updated)
    -> (optional) notes/inspiration/*
    -> (conditional) runs/<id>/auth.md, runs/<id>/trigger.md

  [Group2 评估]
    -> runs/<id>/critique.md
    -> (optional) notes/thinking/*

  Decision
    PASS -> End
    FAIL -> 补信息（input 或看板等待列）-> 回到 Group1
```

---

## 2) 大循环状态机（OpenSpec：优化与治理）

```text
Trigger
  - 任意 runs/<id>/ 文件出现: @BIGLOOP
  - 且 runs/<id>/auth.md 表示 master 已验证

Flow
  [Group3 提案]
    -> runs/<id>/proposal.md

  [Group3 评审]
    -> runs/<id>/review.md

  [Group3 应用]
    -> runs/<id>/meta_patch.md  (逐文件修改动作清单)
    -> (apply changes to specs/prompts/notes/permanent)
    -> runs/<id>/delta.md       (why/impact/rollback)
    -> runs/<id>/changelog.md   (append-only)

  [Regression]
    -> 新开 1–2 个 runs/<new_id>/ 回放 golden cases

Deny Path (non-master)
  -> 仍写 proposal.md 但 status=DENIED
  -> 不允许修改真理源文件
```

---

## 3) 模板迭代子循环（cases → spec 生长 → 回归）

```text
Add cases/*
  -> 抽取可复用规则（rule_table / checklist / rubric）
  -> 通过大循环更新 specs/<spec>/spec.md
  -> 跑回归 runs（至少 1–2 个）
  -> 将稳定的回归案例加入 spec.golden_cases
```

---

## 4) Notes 子循环（inspiration → thinking → permanent → 回写）

```text
inspiration（快照线索）
  -> thinking（诊断与归因假设）
  -> (master + big loop) permanent（受控知识单元：费曼 + BEE）
  -> 回写 specs/prompts（变成可执行规则/清单/模板）
  -> 记录 promotion record + delta/changelog
```
