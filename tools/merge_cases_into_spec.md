# Merge Cases Into Spec（cases → spec 生长操作清单）

目标：当你新增 `cases/` 后，把可复用经验沉淀进 `specs/<spec>/spec.md`，并跑回归保证不退化。

---

## Step 1) 新增/整理 cases

- [ ] 新增 `cases/<spec_name>/case_XXX.md`（遵守 `spec.case_schema`）
- [ ] 在 case 中写清：目标、约束、素材（尤其是 proof_points / banned_words）

---

## Step 2) 抽取规则候选（只做提炼，不直接改 spec）

- [ ] 从新 case 与最近 1–3 次 runs 的 `critique.md` 中汇总复发问题
- [ ] 把候选项按三类整理：
  - rule_table 候选（可执行规则）
  - checklist 候选（可验证检查）
  - rubric 候选（评分维度/权重是否需要调整）

建议把提炼过程写成 `notes/thinking/`（诊断型），不要写业务成品。

---

## Step 3) 走大循环治理（proposal → review → apply）

- [ ] 在目标 run 中加入 `@BIGLOOP`
- [ ] 若需要修改 spec 或永久笔记：必须开启 master（口令短语 + hash 校验）
- [ ] 用 Group3 产出：
  - `proposal.md`（改什么/为什么/边界/回滚/回归计划）
  - `review.md`（风险/遗漏/副作用）
  - `meta_patch.md`（逐文件修改动作清单）
  - `delta.md`（why/impact/rollback/touched_files）
  - `changelog.md`（append-only）

---

## Step 4) 应用变更到真理源（spec/prompt/永久笔记）

- [ ] 按 `meta_patch.md` 修改：`specs/<spec>/spec.md`
- [ ] 必要时更新：`prompts/_groups/*`（流程/约束）
- [ ] 若新增/修改永久笔记：同步写 promotion record，并更新 `notes/INDEX.md`

---

## Step 5) 跑回归 demo（至少 1–2 个 run）

- [ ] 复用 `golden_cases` 运行小循环（Group1→Group2）
- [ ] 记录 PASS/FAIL 与关键 issues
- [ ] 若回归失败：要么回滚，要么再走一轮大循环修复

---

## Step 6) 更新 spec 的最小回归集

- [ ] 把稳定的 case 加入 `spec.golden_cases`
- [ ] 若 spec 变得过大或互相冲突，考虑触发 `spec_split_triggers`
