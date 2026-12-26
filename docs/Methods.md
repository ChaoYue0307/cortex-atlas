# 如何理解和复核这份索引

## 范围与选取

本版使用 2026-12-27 作为检索日期上限。候选索引中最晚的首发日期是 2026-12-24。Europe PMC 四组题名摘要检索，另加 arXiv 两组题名限定检索。每组完整检索式、各组返回条数和排除统计见 [search.json](../dist/data/search.json)。按 DOI 小写字符串去重，没有 DOI 时按来源和记录号去重。arXiv 按去版本号的文章链接去重。未按题名强制合并预印本和期刊版，不可据此统计独立研究数。

| 检索组 | 入口与范围 | 返回数 | 筛除 | 与此前记录合并 | 新增 |
|---|---|---:|---:|---:|---:|
| ad | Europe PMC，AD 与常见 AI 术语 | 7,453 | 49 | 4 | 7,400 |
| lm | Europe PMC，AD 或痴呆与大模型 | 445 | 0 | 142 | 303 |
| extended | Europe PMC，影像、树模型、表征与强化学习等 | 3,912 | 26 | 2,372 | 1,514 |
| agent | Europe PMC，扩展至 MCI、对话与生成模型 | 526 | 0 | 410 | 116 |
| ax | arXiv，题名含 Alzheimer 或 dementia | 911 | 1 | 0 | 910 |
| axlm | arXiv，上述题名与基础模型、语言模型或 Agent | 152 | 0 | 152 | 0 |

候选层有意保留较高召回。检索的术语、语言、索引覆盖和延迟会产生漏检或误收。含 785 条较窄的相关检索命中，不代表都是 LLM 或智能体论文。精选层利用题录、可获得的摘要或原文和会议、出版方页面补充，优先选择任务定义清晰、对实验设计有用的研究，包括非 AI 临床对照、规范和阴性结果。两层存在重叠，不能相加。并未完成每篇全文的独立双人筛选、标准化偏倚评估或结果复现。

## 更正与不确定性

1. 过滤已标记的撤稿、撤回和独立更正通知，已发表的原论文若存在更正，应回到出版社阅读。检查可用的 DOI、PMID 与 [Crossref 的 Retraction Watch](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) 记录，匹配后需人工复核。该源不覆盖所有更正，因此额外查看 PubMed 或 Europe PMC 关联记录和出版方通知。每组筛除数有重叠，按标识去重后排除撤回或撤稿标记 29 条、预印本撤回线索 1 条、通知与勘误条目 25 条、日期或字段问题 3 条。排除操作不评价作者意图。
2. [Fang 等的更正](https://www.nature.com/articles/s43587-023-00396-z) 涉及对照设计描述。[TRIPOD+AI 更正](https://www.bmj.com/content/385/bmj.q902) 仅涉及作者单位。两篇保留并链接通知。对所引版本未查到更正，不能作为方法无误的保证。
3. 信息来源与方法局限分栏记录。预印本表示本索引引用的版本，可能已有后续发表。遇到矛盾优先比较研究人群、时间、干预、结局和研究设计，避免把不同问题上的结论相互抵消。
4. 首版的数据与基准共 93 处外链，初查 88 个不同网址。初查 12 个返回 HTTP 403，4 个返回 503。对照官方页面或书目索引检查来源，并替换部分入口。没有对每份数据执行下载或资格验证。访问条件以各原站为准。
5. 数据门户、衍生挑战和母队列可能重叠。例如 TADPOLE 与 ADNI、Pitt 与相关语音挑战不能自动视为独立外测。严禁将未授权的病历、影像、量表原题和原始语音放入公开仓库或未经批准的第三方服务。见 [TalkBank 规则](https://talkbank.org/0share/rules.html)。

## 药物与新疗法扩展版

专题增补检索覆盖药物提名、生成模型、联合治疗、临床试验和非药物干预。候选索引的原始六组检索不变，专题还查阅出版页面、PubMed、Europe PMC、ClinicalTrials.gov、监管资料和项目官网。属于目的性选取，不能估计各治疗方向的成功率。治疗原始研究与 AI 研究分别解读，临床参照本身未必使用 AI。见[试验范围、处理日期与字段](Registry.md)及[专题](Therapies.md)。

新增的四篇有正式更正的研究分别是[布美他尼研究的致谢](https://doi.org/10.1038/s43587-021-00144-1)、[MAPTRx 作者机构](https://doi.org/10.1038/s41591-023-02639-3)、[多奈单抗研究的停药标准数据](https://doi.org/10.1002/alz.70576)及[辅助阅片研究的利益冲突与工具厂商说明](https://doi.org/10.1001/jamanetworkopen.2026.47582)。与首版合计六篇。更正的影响只按通知范围陈述。另有[共病图网络论文](https://pubmed.ncbi.nlm.nih.gov/37350918/)在不同索引的标识符不一致，舍弃未核实的 DOI。对于相反结果，先对照人群、终点和统计设计，例如[疫苗自然实验](https://pubmed.ncbi.nlm.nih.gov/41579903/)与[方法复核](https://pubmed.ncbi.nlm.nih.gov/42754179/)。

## 文件与复现

- `papers.json` 的 `focus` 标出专题。主要来源是 `url`，`date` 是首发或版本日期，`year` 是显示年度，部分按卷期年，`versionDate` 是所引 arXiv 更新日期。正式更正位于 `notices`。作者从来源元数据整理，TADPOLE 长作者组简写为等。
- `datasets.json` 包含地区、模态、用途、申请和风险。`benchmarks.json` 将任务、划分、指标与现状分列。`proposals.json` 的三类关联字段使用对应表的本地 ID。
- `candidates.json` 每行依次为日期、题名、期刊或来源、DOI、记录网址、粗类型、检索组数组。原始记录与题名版权归各来源。未收录论文全文或原文摘要。arXiv 数据来自 [arXiv API](https://info.arxiv.org/help/api/index.html)，感谢 arXiv 提供开放访问服务。另见 [Europe PMC API](https://europepmc.org/RestfulWebService)。
- 运行 `python3 tools/harvest.py --output <空目录>` 暂存题录与差异，核对后用 `--apply <同一目录>` 更新。历史日期上限不会复原历史数据库。详见[每周核查流程](Weekly.md)。
- 执行 `python3 tools/derive.py` 重建导出，运行两组单元测试，再运行 `python3 tools/release.py` 打包。核查后再发布，避免把机器命中直接升级为精选。
