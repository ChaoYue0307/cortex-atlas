# 临床试验登记索引

[检索试验](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#trials) · [药物与干预专题](Therapies.md) · [原始字段定义](https://clinicaltrials.gov/data-api/about-api/study-data-structure) · [使用条款](https://clinicaltrials.gov/terms-conditions)

数据源为美国政府的 [ClinicalTrials.gov](https://clinicaltrials.gov/)。本次 API 报告数据处理时间为 **2026-12-22T10:00:05**。这是一份可复核的历史快照。登记内容由研究责任方提供，随时可能修订。实际招募、结果、方案与日期请打开 NCT 原页核实。本站不对原库主张所有权。

## 怎样得到这 2,205 条记录

| 筛选步骤 | 留下的登记数 | 目的 |
|---|---:|---|
| API v2 检索 Alzheimer Disease，限制介入研究 | 3,444 | 保持较宽的入口，包含历史试验 |
| 主要目的为治疗、预防或支持照护 | 2,549 | 移除仅诊断、筛查、基础科学等目的 |
| 简题或登记病种包含 alzheim，忽略大小写 | 2,205 | 降低扩展检索引入的其他病种与缩写误收 |

最后一层中，治疗 1,792 条，预防 179 条，支持照护 234 条。另有 1,719 条标作随机分组，1,239 条标作已完成，517 条在该库贴出结果。这三个条件存在交集。用页面同时选择 III 期、随机分组、已贴出结果，可复现 94 条。跨阶段的 II/III 期也会命中 III 期。

筛选会漏掉仅在详细描述里体现 AD 的研究。例如 [A4](https://clinicaltrials.gov/study/NCT02008357) 在该次返回的简题和病种里没有相应字串，故在精选文献中另行收录。也会包含照护者、混合病因或只测 AD 相关指标的研究。没有逐条确认病理诊断。登记数量不等于药物数量、患者数量或独立试验家族数量，不能与 [Cummings 等的 2026 年管线年报](https://doi.org/10.1002/trc2.70251) 直接作增减比较。年报以 2026 年 1 月 1 日为观察点，采用在研药物和特定状态口径。

## 原始数据的处理

[trials.json](../dist/data/trials.json) 保留查询、源库处理时间、各目的原始计数、筛选规则与记录。逐页检查 NCT 编号唯一、总量完整及处理版本稳定。按最后更新日和 NCT 号倒序排列。研究设计与名称使用登记信息，保留原拼写、缺失项和缩略语。界面的部分中文检索词按 therapy.js 中的英文字串匹配辅助查找，不改原文，不作受控词表或机制分类。未收录联系方式、地点、方案全文、次要终点和结果数值，不包含个人级病历。

| 存储字段 | API v2 字段与变换 |
|---|---|
| id、title、conditions | NCTId、BriefTitle、Condition。病种保留数组 |
| purpose、status、phases、allocation | DesignPrimaryPurpose、OverallStatus、Phase、DesignAllocation。界面转中文，空分期和不适用分开 |
| posted、updated、results | StudyFirstPostDate、LastUpdatePostDate、HasResults。只保留日期与披露标志 |
| size | EnrollmentCount 与 EnrollmentType。实际和预计人数分列标记 |
| interventions | 每项保留 InterventionType 与 InterventionName，包括对照，用二元数组存储 |
| endpoints | 每个主要终点保留 PrimaryOutcomeMeasure 和 PrimaryOutcomeTimeFrame，次序与原库相同 |
| CSV 导出 | 补充来源、处理日期和原页链接。嵌套字段以 JSON 表示，对可能触发表格公式的文本做转义 |

[trialStats.json](../dist/data/trialStats.json) 从以上记录派生，仅提取统计和专题用到的简题。“未贴出结果”只描述该登记页，可能已有论文或会议披露。多次随访不自动视为独立复现。临床终点与替代终点分别核对。若要模拟当年的预测，必须回到原库 History of Changes 查询当时版本，不能用当前快照假装时间隔离。

## 更新

运行 `python3 tools/trials.py --output <空目录>`。核查 `review-trials.json` 中新增、消失和字段变更列表，并打开有实质改动的原页。确认没有版本回退、总量异常或筛选条件变化，再把暂存的 trials.json 复制到 dist/data，重建派生内容并更新此文及 README 的日期和计数。服务器不可用时保留原日期与原快照。自动检索脚本不会直接覆盖发布目录。
