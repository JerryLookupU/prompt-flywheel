# Prompt Flywheel 说明书（ZH）

> 一套“文件化状态机”的 Prompt 飞轮仓库：用固定文件槽位把 **交付（小循环）** 与 **治理（大循环）** 拆开，让无上下文的代理也能稳定跑通并可审计地演进。

---

## 1. 你需要记住的 4 条铁律

1) **真理源**只有：`specs/` 与 `prompts/`（`runs/` 只是记录，不定义规则）。  
2) **输出必须写文件**：不要把最终结论只留在对话里。  
3) **三组职责不可越界**：Group1 交付、Group2 诊断、Group3 治理。  
4) **想改系统资产必须走大循环**：改 `specs/` / `prompts/` / `notes/permanent/` 需要大循环证据链（proposal→review→apply→delta→changelog），且仅 master 允许改受控资产。

---

## 2. 目录结构（你会频繁用到）

```text
prompt-flywheel/
  specs/           # 可执行规范（真理源）
  prompts/         # 三组母模板 + 可选业务 prompts（真理源）
  cases/           # 可回放案例（用于回归与 spec 生长）
  runs/            # 运行记录（每一轮小循环/大循环的输入输出）
  notes/           # inspiration/thinking/permanent + promotions 记录
  docs/            # 上手/工作流/术语/说明书
  tools/           # 可操作清单（checklist 文档）
  scripts/         # pf.py：自检/扫描/初始化等脚本
  bin/             # prompt-flywheel：命令入口
  .auth/           # master 权限治理（hash）
```

---

## 3. 三组（Group1/2/3）做什么

- **Group1（执行）**：做交付。
  - 允许：使用看板、生成 `output.md`、更新 `kanban.md`。
  - 必须：写 `reasoning.md`；扫描触发与授权并写 `auth.md` / `trigger.md`。
  - 禁止：修改 `specs/`、`prompts/`、`notes/permanent/`。

- **Group2（评估）**：只做诊断。
  - 允许：引用证据、给出归因与方向性建议（不写最终成品）。
  - 禁止：输出可直接发布的完整业务成品；禁止改写 `output.md`。

- **Group3（进化）**：做系统治理。
  - 允许：修改 `specs/`、`prompts/`、流程文档与 `notes/permanent/`（受控）。
  - 必须：走 OpenSpec 证据链并写入 `runs/<run_id>/`。
  - 非 master：必须拒绝执行，并在 `proposal.md` 标记 `status: DENIED`。

模板入口：
- `prompts/_groups/group1_execution.md`
- `prompts/_groups/group2_critique.md`
- `prompts/_groups/group3_meta.md`

---

## 4. 小循环（交付闭环）

目标：**稳定产出可评估的交付物**。

### 4.1 输入（固定槽位）

- `specs/<spec_name>/spec.md`
- `runs/<run_id>/input.md`
- `runs/<run_id>/kanban.md`
- （可选）`runs/<run_id>/context_pack.md`

### 4.2 输出（固定槽位）

- Group1 输出：
  - `runs/<run_id>/output.md`
  - `runs/<run_id>/reasoning.md`
  - 更新后的 `runs/<run_id>/kanban.md`
  - 控制面：`runs/<run_id>/auth.md`、`runs/<run_id>/trigger.md`
  - （推荐）`runs/<run_id>/context_pack.md`
- Group2 输出：
  - `runs/<run_id>/critique.md`（PASS/FAIL + issues + attribution + recommendations）

### 4.3 PASS / FAIL 分流

- **PASS**：本轮结束。
- **FAIL**：优先补信息（写入 `input.md` 或让 Group1 把问题落在看板等待列），再重跑 Group1→Group2。必要时进入大循环。

---

## 5. 大循环（OpenSpec：治理闭环）

目标：**演进真理源与受控知识**，让后续小循环更稳定。

### 5.1 触发与权限（两个条件）

- 触发：任意 `runs/<run_id>/` 文件出现 `@BIGLOOP`
- 授权：在任意 `runs/<run_id>/` 文件出现口令短语

  ```text
  我的密码是: <password>
  ```

Group1（或脚本）会：
- 计算 `SHA256(password)` 并与 `.auth/master_pass.sha256` 比对
- 写入 `runs/<run_id>/auth.md` 与 `runs/<run_id>/trigger.md`

### 5.2 允许 / 拒绝 的文件契约

- **请求进入大循环**（出现 `@BIGLOOP`）：
  - 至少应有：`runs/<run_id>/proposal.md`
- **允许进入大循环**（`runs/<run_id>/trigger.md` 显示 `allowed: true`）：
  - 必须齐全：
    - `proposal.md` → `review.md` → `meta_patch.md` → `delta.md` → `changelog.md`
- **拒绝进入大循环**（`allowed: false`）：
  - `proposal.md` 必须标记：`status: DENIED`
  - 其余 OpenSpec 文件可选（建议写空壳用于审计“未执行”）

### 5.3 apply 怎么落地

`meta_patch.md` 是逐文件动作清单。按它去改真理源（例如 `specs/`、`prompts/`、`notes/permanent/`）。

完成 apply 后：必须跑 1–2 个回归 run（优先 `spec.golden_cases`）。

---

## 6. 写 SPEC / 写 Case（最小可用）

### 6.1 SPEC 最小字段

见：`specs/SCHEMA.md`。你至少需要：

- `goal` / `audience`
- `constraints`（硬约束）
- `deliverable_format`（交付结构）
- `tone`
- `evaluation_rubric`（最好包含 `reasoning_alignment`）
- `rule_table`（可执行规则）
- `checklist`（可验证检查）
- `case_schema`（案例字段定义）

### 6.2 Case 的作用

Case 用于：
- 给 Group1 提供稳定素材（事实、proof_points、禁用词等）
- 给 Group2 提供可重复评估的基准
- 做回归（`golden_cases`）

示例：`cases/example_copywriting/case_001.md`

---

## 7. Notes（三层笔记 + 晋升）

> 目标：把“灵感/诊断/知识”分层，避免把 runs 变成规则源。

- `notes/inspiration/`：线索与观察（快照）
- `notes/thinking/`：诊断、归因假设、建议方向（不写业务成品）
- `notes/permanent/`：受控永久笔记（可复用知识单元，必须 master + 大循环）
- `notes/_promotions/`：晋升记录

永久笔记必须使用“费曼 + BEE（Breakdown→Explain→Examples→Evaluate）”，并包含“如何回写 spec/prompt”步骤。

---

## 8. CLI（自检 / 扫描 / 初始化）

入口：`bin/prompt-flywheel`

```bash
# 仓库级自检（检查固定文件是否齐全、demo 是否可发布等）
bin/prompt-flywheel check

# 单个 run 自检（检查最小文件集、big loop 合同一致性等）
bin/prompt-flywheel check-run 0001_demo

# 扫描授权与触发，写出 auth.md / trigger.md（可选插入 BL-001 卡）
bin/prompt-flywheel scan-run 0002_your_run --patch-kanban

# 从模板初始化一个新 run 目录
bin/prompt-flywheel init-run 0003_your_run --from 0001_demo

# 清理脚本写入产生的备份文件（先 dry-run，再 --apply）
bin/prompt-flywheel clean-bak
bin/prompt-flywheel clean-bak --apply
```

提示：
- 如系统 `python` 不可用，可用环境变量指定：`PYTHON=/path/to/python bin/prompt-flywheel ...`

---

## 9. 常见问题（FAQ）

### Q1: 为什么会出现很多 `*.bak.*` 文件？

`scan-run` 等脚本会在覆盖写入前备份非空文件（便于审计与回滚）。  
用 `bin/prompt-flywheel clean-bak` 查看/清理（默认 dry-run）。

### Q2: 我把 `@BIGLOOP` 写进 run 了，但大循环怎么没跑？

`@BIGLOOP` 只是请求。需要：
- master 授权通过（口令短语 + hash 校验 → `auth.md` 显示 verified）
- `trigger.md` 显示 `allowed: true`
- 然后再跑 Group3（它会产出 proposal/review/apply 证据链）

### Q3: `.auth/master_pass.sha256` 是不是安全机制？

它是仓库内的轻量治理门禁，不等同生产级安全系统。真实使用请替换 DEMO hash，并避免提交明文口令。

---

## 10. 进一步阅读

- 从零跑通：`docs/START_HERE.md`
- 工作流总览：`docs/WORKFLOWS.md`
- 术语表：`docs/GLOSSARY.md`
- runs 自检清单：`tools/check_runlist.md`
- cases → spec 生长清单：`tools/merge_cases_into_spec.md`

