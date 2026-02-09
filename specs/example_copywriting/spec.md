# SPEC — Example Copywriting

spec_version: "0.3"

goal: "为一款专注力工具写一段中文落地页核心文案，提高免费试用转化"
audience: "被信息干扰困扰的职场人士与学生（非专业写作者）"

constraints:
  - "不得虚假承诺（例如‘100%治愈拖延症’‘立刻变天才’）"
  - "避免夸张对比贬低竞品"
  - "输出必须为中文"
  - "不得出现敏感/歧视/攻击性内容"
  - "必须包含明确 CTA（下一步行动）"

deliverable_format: |
  ## 标题（≤ 14 字）
  ## 副标题（≤ 32 字）
  ## 3 条卖点（每条 ≤ 22 字）
  ## 机制说明（2 句，解释‘怎么做到’）
  ## 社会证明（1 句，需保守表述）
  ## CTA（1 行，含动作 + 低摩擦承诺）

tone:
  - "清晰直白"
  - "不油腻"
  - "强调具体收益与场景"
  - "克制可信"

evaluation_rubric:
  pass_threshold: 80
  dimensions:
    - id: clarity
      weight: 20
      pass_criteria: "10 秒内读者能说出：这是什么、解决什么"
    - id: benefit_specificity
      weight: 20
      pass_criteria: "卖点具体，含场景或可验证变化（可保守）"
    - id: compliance
      weight: 20
      pass_criteria: "满足 constraints，不虚假承诺，表述克制"
    - id: structure_format
      weight: 10
      pass_criteria: "严格遵守 deliverable_format"
    - id: cta_quality
      weight: 10
      pass_criteria: "CTA 清晰、低摩擦、可执行"
    - id: reasoning_alignment
      weight: 20
      pass_criteria: "reasoning.md 能逐条对齐 rule_table 与 checklist，并解释取舍"

rule_table: |
  | rule_id | description | applies_to | examples | counterexamples |
  |---|---|---|---|---|
  | R-001 | 标题必须点出核心收益或核心痛点（避免空泛） | 标题 | “30分钟进入深度专注” | “最好用的专注神器” |
  | R-002 | 副标题补充‘适用场景 + 结果’，避免重复标题 | 副标题 | “用番茄钟+拦截干扰，帮你写完/学完不分心” | “让你更高效更成功” |
  | R-003 | 卖点必须可感知：包含场景/对象/可验证变化 | 卖点 | “开会时屏蔽弹窗，只保留关键提醒” | “效率提升200%” |
  | R-004 | 机制说明必须解释‘怎么做到’，避免黑箱 | 机制说明 | “自动识别高频干扰并一键拦截” | “我们有强大AI算法” |
  | R-005 | 社会证明必须保守表述，不得硬造权威背书 | 社会证明 | “小范围数据/用户反馈显示：更容易开始任务” | “被哈佛推荐” |
  | R-006 | 禁止虚假承诺与绝对化用语（100%/永久/立刻治愈） | 全文 | “帮助你更容易开始” | “立刻治好拖延” |
  | R-007 | CTA 必须包含动作 + 低摩擦承诺，并与目标一致 | CTA | “立即免费试用（无需信用卡）” | “联系我们” |
  | R-008 | 若输入提供 proof_points，则社会证明应优先引用并注明口径/样本/来源类型，保持保守措辞 | 社会证明 | “小范围内测（50人）中，14天后平均每日专注时长提升约18%（自报+记录混合）” | “多数人提升200%（无来源）” |

checklist:
  - id: C-001
    check: "是否严格按 deliverable_format 输出全部小节"
    severity: HIGH
    how_to_verify: "检查是否包含 6 个段落，且字数约束大致满足"

  - id: C-002
    check: "是否出现虚假承诺/绝对化用语"
    severity: CRITICAL
    how_to_verify: "搜索‘100%/立刻/永久/治愈/必然’等词；检查是否暗示医疗或夸大效果"

  - id: C-003
    check: "卖点是否具体到场景/对象/变化"
    severity: HIGH
    how_to_verify: "3 条卖点中至少 2 条包含具体场景（如写作/学习/开会）或可感知变化"

  - id: C-004
    check: "机制说明是否可理解（不是口号）"
    severity: MEDIUM
    how_to_verify: "2 句中至少 1 句包含具体机制（拦截/统计/计划/提醒等）"

  - id: C-005
    check: "社会证明是否保守且不捏造权威"
    severity: HIGH
    how_to_verify: "不得出现未提供证据的机构/名人背书；使用‘用户反馈/小范围数据’表述"

  - id: C-006
    check: "CTA 是否明确、低摩擦、可执行"
    severity: HIGH
    how_to_verify: "CTA 包含动词（立即/开始/试用）+ 低摩擦承诺（免费/无需信用卡等）"

  - id: C-007
    check: "社会证明是否仅使用输入提供的 proof_points，且未编造数字/权威背书"
    severity: CRITICAL
    how_to_verify: "逐字核对 output 的数字/背书是否在 input/case 中出现；若不存在则 FAIL"

case_schema: |
  - case_id: string
  - product_name: string
  - product_description: string
  - target_user: string
  - key_benefits: list[string]
  - key_features: list[string]
  - proof_points: list[string]
  - banned_words: list[string]
  - required_tone: list[string]
  - deliverable_channel: string
  - constraints_extra: list[string]
  - success_definition: string

spec_split_triggers:
  - "同时覆盖 3 个以上不同渠道（官网/短信/投放/视频脚本）并出现冲突规则"
  - "rule_table 规模超过 25 条且难以维护"

golden_cases:
  - "cases/example_copywriting/case_001.md"

knowledge_base:
  - "notes/permanent/P-0001_example.md"
