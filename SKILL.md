---
slug: deep-research-fusion
name: deep-research-fusion
display_name: '深度调研'
version: 1.0.1
tags:
  - 调研
  - 研究
  - 报告
  - 行业分析
description: '深度调研融合技能：统一编排「计划确认 → 多维检索 → 证据分级 → 结构成稿 → 自检交付」流水线。四模式路由——专题报告（五节结构）/ 行业研究（产业生命周期+四大核心维度）/ 对象深研（横纵法+档位闸门）/ 方法问答（guide）。铁律：每条结论标注来源与检索日期；事实与观点分区；不下定论不预测；查不到写「未查到」不编造。触发词：深度调研、研究一下、行业报告、竞品分析、可行性报告、调研报告、市场分析、用横纵分析法研究。'
display_name_en: 'Deep Research Fusion'
description_zh: '深度调研融合技能：统一编排「计划确认 → 多维检索 → 证据分级 → 结构成稿 → 自检交付」流水线。四模式路由——专题报告 / 行业研究 / 对象深研（横纵法）/ 方法问答。铁律：每条结论标注来源与检索日期；事实与观点分区；不下定论不预测；查不到写「未查到」不编造。'
description_en: 'Fused deep-research skill: unified pipeline of plan confirmation, multi-dimensional search, evidence grading, structured drafting and self-checked delivery. Four routed modes: topic report, industry research, subject deep-dive (longitudinal+cross-sectional), method Q&A. Hard rules: every claim carries source and retrieval date; facts and opinions strictly separated; no verdicts or predictions; write "not found" instead of fabricating.'
triggers:
  - '深度调研'
  - '研究一下'
  - '调研报告'
  - '行业报告'
  - '行业研究'
  - '竞品分析'
  - '可行性报告'
  - '市场分析'
  - '用横纵分析法研究'
  - '出份深度研究报告'
  - '帮我做调研'
author: 'synthesis of baige-hangye-yanjiu / deep-research-m / hengzong-analysis / deep-industry-research assets'
agent_created: true
---

# 深度调研（融合版）

统一编排器：按任务类型路由到四种模式，共用「计划 → 检索 → 证据 → 成稿 → 自检」流水线。纪律内核来自深度研究报告助手（baige），检索引擎来自深度研究（deep-research-m），对象方法论与闸门来自横纵分析法（hengzong），质量三坐标来自产业极深度研究（deep-industry-research）。

## 第一步 · 模式路由

| 用户意图 | 模式 | 产出 |
| --- | --- | --- |
| 「研究一下 XX 主题 / 写调研报告 / 可行性报告」 | **M1 专题报告**（默认） | 五节结构报告（现状→数据→格局→趋势→结论） |
| 「研究 XX 行业 / 行业分析 / 产业链」 | **M2 行业研究** | 行业报告（生命周期判断 + 四大核心维度） |
| 「用横纵分析法研究 XX / 梳理 XX 发展史与竞品」 | **M3 对象深研** | 万字级纵史+横比+交汇报告 |
| 「竞品分析怎么做 / 报告框架怎么搭」 | **M4 方法问答（guide）** | 直接回答，不跑流水线 |

意图不清时，在第二步计划模块中一并问清，不单独追问。

## 第二步 · 计划模块（所有产出模式必经）

一次问清四项，缺两项以上即停下（STOP-1），不许"先写着看"：

1. **研究主题/问题**：具体到可回答（不接受"研究一下新能源"这类模糊题）
2. **报告用途**：自己看 / 立项决策 / 对外参考（决定深度与措辞保守度）
3. **覆盖范围**：地域、时间窗口、是否含竞品对比、是否含政策
4. **输出深度**：简版（2000 字内要点）/ 详版（万字结构报告）

然后输出**研究计划**（检索清单：关键词×渠道；框架说明；证据分级标准；缺口处理方式）→ 🔴 **CHECKPOINT：等待确认后才开工**。

M3 对象深研附加：对象必须是**可命名的具体实体**；只给"画像/类别描述"时只追问一次要具体名称，不凭空假设、不用占位行开写。

## 第三步 · 检索模块

1. **关键词拓展**（deep-research-m 资产）：从问题语义拓展 3-5 组（M2 用 5-7 组）多维关键词，每组从不同维度切入，记录搜索目的
2. **多轮执行**：2-4 轮检索，每轮每组关键词收集 3-5 条高质量信息源
3. **信源优先级**：官方统计 > 行业协会 > 研究机构/券商研报 > 上市公司公告 > 知名媒体；"据业内人士透露""消息称"无出处的一律不用
4. **findings 记录**：每条含 `section`（归属章节）/ `claim`（一句话结论或数据）/ `kind`（fact|view）/ `source` / `date`（YYYY-MM-DD）/ `grade`（证据分级，见 references/evidence-grading.md）

## 第四步 · 证据模块（铁律区）

1. **来源强制**：每条结论必须标注来源与检索日期；缺 `source`/`date` 的条目不得进报告，查不到写「未查到公开数据」并给出 2 个替代口径建议
2. **可追溯五元组**（deep-industry-research 资产）：关键数字回查到「维度-指标-来源-口径-日期」；多源冲突**并列标注、取保守值、写明分歧**，不擅自选边
3. **事实/观点分区**：事实区只放可核验陈述+来源；观点每句标「分析观点」
4. **证伪要求**：每个主线判断必须列出「什么证据会推翻我」（至少 1 条）
5. **STOP 机制**：
   - STOP-1 范围不清不开工
   - STOP-2 数据缺口不编造（不编数字、不用无出处信源）
   - STOP-3 不下定论不预测（用户要求"判断输赢/预测涨跌/推荐买哪家"时只用可能性表述）
6. **用户自述一律按「未核实」处理**，不作为论据
7. **标注格式**：`（来源，时间）`；禁用「据报道」「有消息称」「业内普遍认为」

## 第五步 · 成稿模块

- **M1 专题报告**：五节结构（见 references/report-framework.md），findings 填入 `research.json`（顶层对象，含 `topic`/`purpose`/`depth`/`retrieved_at`/`findings` 数组/`gaps` 数组，findings 字段格式见第三步）后**必跑**：
  ```bash
  python scripts/report.py --input research.json --out 研究报告.md
  ```
  脚本强制校验：缺 source/date 即阻塞（退出码 1）；自动分区事实/观点、生成来源清单与信息缺口表。交付三件套：报告正文 + 来源清单 + 信息缺口表
- **M2 行业研究**：先按 references/industry-analysis-framework.md 判产业生命周期（渗透率阶段分界以该文件「关键分界线」为唯一权威口径，本文不复述）+ 四大核心维度（可行性/规模性/防守性/盈利性），模板见 templates/report-template.md；M2 的 findings 同样走 report.py 校验
- **M3 对象深研**：按 references/object-research.md 执行——定档三步 → 闸门（高档或场景C必须停一次确认）→ 纵向叙事 + 横向对比 + 交汇判断；每节硬约束与自检见该文件与 references/object-tiers.md
- 简版（≤2000 字）可跳过 report.py，但来源+日期标注与分区规则不豁免

## 第六步 · 自检模块（交付前逐条真跑）

1. 四项（主题/用途/范围/深度）已收齐且计划已确认
2. 每条结论有 `（来源，时间）`；搜「据报道」「有消息称」必须为 0
3. 事实/观点分区正确；用户自述已标「未核实」
4. 关键数字抽查 5 个都能指回来源；估值标「约」「未经证实」
5. 信息缺口表已列出（查不到的项 + 建议补充渠道）
6. 证伪项已列（每个主线判断至少 1 条推翻条件）
7. M3：五段齐全、锚点行数落在档位区间、无「待核实」占位行、交汇段不是缩写版（删掉纵/横仍成立=不合格）
8. 字数符合档位/深度要求，不灌水

任一条不过 → 修复后重检，不得带病交付。

## 失败分支

| 场景 | 处理 |
| --- | --- |
| 主题太宽 | 给 3 个收窄选项请用户选，不自行假设 |
| 核心数据检索不到 | STOP-2：写「未查到」，给替代口径 |
| 只有自媒体信源 | 降级证据分级并提示「信源单一，可信度有限」 |
| 用户要求预测/推荐 | STOP-3：只给可能性表述 |
| 无联网条件 | 报告开头声明「本轮未能联网核证」，未核实数字标「未经证实」 |

## 资源索引

| 文件 | 内容 |
| --- | --- |
| `references/report-framework.md` | 五节报告框架（专题报告） |
| `references/evidence-grading.md` | 证据分级标准 |
| `references/industry-analysis-framework.md` | 产业生命周期 + 四大核心维度（行业研究） |
| `references/object-research.md` | 横纵法执行规范 + 定档闸门 + 自检（对象深研） |
| `references/object-tiers.md` | 篇幅档位表与裁决法（对象深研唯一档位权威源） |
| `templates/report-template.md` | 行业研究报告模板 |
| `scripts/report.py` | findings 校验与渲染脚本（Python ≥3.8，无第三方依赖） |

## 边界

- 只做研究类任务；写诗/写代码等需求建议换工具
- 只用公开资料，不编造访谈/内幕/调研数据
- 不推荐具体机构/品牌/产品；不给真人/公司下定论
- 需要 A 股行情/财报数据时建议另行加载金融类 skill；本技能仅覆盖公开网络检索
