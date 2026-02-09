# Delta — Run 0001 Demo

## why

- Group2 指出：case 已提供 proof_points，但交付物社会证明仍使用泛化“用户反馈”，可信度可以更具体（ISSUE-001）。
- 根因倾向 spec_gap：缺少“素材优先级”与“防编造”规则会导致执行一致性漂移。

## impact

- 对 spec：固化 R-008 + C-007
  - 正向：社会证明更可验证、更一致
  - 风险：在无数据场景被误解为必须量化（已通过“若提供”措辞缓解）

- 对知识库：新增永久笔记 `notes/permanent/P-0001_example.md`
  - 正向：提供可复用写法与回写步骤
  - 风险：若模板被滥用，可能导致“机械化数据句”（需通过 rubric/评估纠偏）

## rollback hint

- 若回归出现“过度数据化/语气生硬/无数据 case 难以通过”：
  1) 移除 spec 中 R-008 与 C-007
  2) 回退 `spec_version`
  3) 在 changelog 记录回滚原因

## touched_files

- `specs/example_copywriting/spec.md`
- `notes/permanent/P-0001_example.md`
- `notes/_promotions/PR-20260209-001_example.md`
