# prompt-flywheel — 最终确认与审查（2026-02-09）

结论：**项目结构完整，可作为“可运行的 Prompt 飞轮模板仓库”发布**。  
状态：**PASS（带警告项）**。

本审查覆盖：
1) 整体架构流程  
2) 三组母模板（细节提示词）  
3) 数据流转与脚本检查（是否存在明显 bug）

---

## A. 完整性（项目是否完整）

### A1) 最小可发布要素齐全（PASS）

- 入口与工具链：`bin/prompt-flywheel` + `scripts/pf.py`
- 真理源：`specs/`（含 `SCHEMA.md` 与示例 spec）+ `prompts/`（三组母模板，中英双语）
- 运行记录：`runs/`（含完整 demo run）
- 文档：上手、工作流、术语表、说明书
- 工具清单：runs 自检清单、cases→spec 生长清单

### A2) 交付与治理闭环可回放（PASS）

已具备：
- 小循环固定槽位：`input.md` / `kanban.md` / `output.md` / `reasoning.md` / `critique.md`
- 控制面审计：`auth.md` / `trigger.md` / `context_pack.md`
- 大循环证据链（OpenSpec）：`proposal.md` / `review.md` / `meta_patch.md` / `delta.md` / `changelog.md`

并且 `bin/prompt-flywheel check` 与 `check-run` 在 demo run 上可通过。

---

## B. 架构流程审查（PASS）

### B1) 三角解耦清晰（PASS）

- Group1：执行交付 + 看板状态机 + 控制面扫描
- Group2：诊断/归因/方向建议（强约束禁止产出交付成品）
- Group3：治理演进（权限门禁 + 变更范围限制 + OpenSpec 证据链）

### B2) 真理源与记录边界明确（PASS）

- `specs/` 与 `prompts/` 为规则源  
- `runs/` 仅记录当轮输入输出，不定义规则  
- `notes/permanent/` 作为受控知识单元，要求 master + 大循环

---

## C. 细节提示词（模板）审查（PASS）

### C1) Group1 模板（PASS）

优势：
- 固定输入输出槽位清晰；强制写 `reasoning.md` 与控制面文件
- 明确“缺信息不猜”的处理路径（落到看板等待列 + 在 reasoning 解释）
- 推荐 `context_pack.md`，支持回溯与防上下文污染

注意点（建议）：
- 真实使用时建议在 spec 中明确“允许引用哪些 notes/permanent”，避免过度装载

### C2) Group2 模板（PASS）

优势：
- 明确禁止输出可发布成品与禁止改写 `output.md`
- 强制证据化（引用 spec/input/output/reasoning 的可核对片段）
- 结构化 `critique.md` schema 便于重复评估

### C3) Group3 模板（PASS）

优势：
- 权限门禁明确（auth + trigger 双条件）
- 变更范围限制默认 3 文件，保证可追溯
- OpenSpec 产物定义清晰，并要求回归计划

---

## D. 数据流转与脚本审查（PASS，已修复一处一致性 bug）

### D1) 控制面扫描与写入（PASS）

- `scan-run` 会扫描 run 内文件并写出 `auth.md` / `trigger.md`（带备份）
- 支持可选把 BL-001 卡插入“当前看板 TODO”（best-effort）

### D2) `check-run` 的 big loop 判定一致性（FIXED）

修复点：
- 之前 `check-run` 用 `runs/<id>/` 里“任意文件包含 @BIGLOOP”作为触发条件，会把控制面文件（`trigger.md`）自身也算进去，导致出现“自触发”的风险。
- 现在判定逻辑改为：**只在非控制面文件中发现 @BIGLOOP 才算 run 内容触发**，并要求 `trigger.md` 与实际内容一致；且在 `allowed=false` 时要求 `proposal.md` 标记 `status: DENIED` 作为最小审计记录。

相关变更：
- `scripts/pf.py`
- `runs/README.md`
- `tools/check_runlist.md`

---

## E. 警告项（不影响“完整”，但影响真实落地）

### E1) master hash 仍是 DEMO（必须替换）

`bin/prompt-flywheel check` 会提示：
- `.auth/master_pass.sha256` 仍为 demo hash

建议：
- 真实使用前替换为你自己的 SHA256（不要提交明文口令）

### E2) 存在较多 `*.bak.*` 备份文件

原因：
- 脚本在覆盖写入前会备份非空文件，便于审计与回滚

建议：
- 发布前清理：`bin/prompt-flywheel clean-bak --apply`（先 dry-run）

---

## F. 最终确认（Release Checklist）

建议按以下顺序做最终确认：

1) `bin/prompt-flywheel check` 通过（允许 WARN，但理解其含义）
2) 至少 1 个 demo run `check-run` 通过（如 `0001_demo`）
3) 确认 README/START_HERE/MANUAL 链接可读
4) 真实使用前替换 DEMO master hash
5) 如需干净仓库：清理 `*.bak.*`

