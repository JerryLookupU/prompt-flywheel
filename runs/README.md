# runs/（运行记录）

`runs/` 是运行态记录目录：

- 只记录每一轮小循环/大循环的输入输出
- 不作为规则来源（真理源永远是 `specs/` 与 `prompts/`）

---

## 命名规范

- `runs/<run_id>/`：`<run_id>` 建议 `0001_demo`、`0002_xxx` 这种可排序形式。

---

## 每个 run 的最小文件集

小循环（必须）：
- `input.md`
- `kanban.md`
- `output.md`
- `reasoning.md`
- `critique.md`

大循环（请求 / 允许 / 拒绝）：
- 当任意 run 文件出现 `@BIGLOOP`：表示“请求进入大循环”
  - 至少应有：`proposal.md`
- 当 `runs/<run_id>/trigger.md` 显示 `allowed: true`（已验证 master 且触发）：
  - 必须齐全：`proposal.md` / `review.md` / `meta_patch.md` / `delta.md` / `changelog.md`
- 当 `allowed: false`（非 master 或未验证）：
  - `proposal.md` 必须标记 `status: DENIED`
  - 其他 OpenSpec 文件可选（可写空壳用于记录“未执行”）

控制面（用于审计）：
- `auth.md`
- `trigger.md`
- `context_pack.md`

---

## Demo

- `runs/0001_demo/` 提供：一套完整小循环 + 一套完整大循环示例。
