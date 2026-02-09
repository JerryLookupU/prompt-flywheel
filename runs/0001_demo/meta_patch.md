# Meta Patch — Apply Plan（Run 0001 Demo）

目标：仅修改 spec（spec_only），把“社会证明在有 proof_points 时优先引用 + 防编造”固化为可执行规则；并沉淀为永久笔记供复用。

---

## Patch Actions（逐文件逐条）

1) Edit: `specs/example_copywriting/spec.md`
   - Ensure: `spec_version: "0.3"`
   - rule_table:
     - Add/Confirm R-008：有 proof_points 时社会证明优先引用并注明口径（保守表述）
   - checklist:
     - Add/Confirm C-007：不得编造未提供的数字/权威背书；引用必须可核对
   - knowledge_base:
     - Add/Confirm `notes/permanent/P-0001_example.md`

2) Add: `notes/permanent/P-0001_example.md`
   - 内容：费曼 + BEE
   - Backwrite：明确如何回写到 spec 的 rule_table/checklist 与回归计划

3) Add: `notes/_promotions/PR-20260209-001_example.md`
   - 记录 I→T→P 晋升证据链（authorized=true，来自 master run）

---

## Exact Edits（copy-ready）

### A) rule_table: R-008（示例句）

| R-008 | 若输入提供 proof_points，则社会证明应优先引用并注明口径/样本/来源类型，保持保守措辞 | 社会证明 | “小范围内测（50人）中，14天后平均每日专注时长提升约18%（自报+记录混合）” | “多数人提升200%（无来源）” |

### B) checklist: C-007

- id: C-007
  check: "社会证明是否仅使用输入提供的 proof_points，且未编造数字/权威背书"
  severity: CRITICAL
  how_to_verify: "逐字核对 output 的数字/背书是否在 input/case 中出现；若不存在则 FAIL"
