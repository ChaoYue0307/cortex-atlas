# 研究提案与验证路径

以下是研究设计建议，尚未证明效果、首创性或临床价值。

## 新证据出现时，Agent 该改哪一句？

**优先验证**　同一药物的新试验，可能只改变某一类患者和某一种结局的判断。优先做这项，因为只需公开文献信息就能试验。

**已有工作**　DALK 已做图谱问答，ET-RAG 已按研究设计与时效重排。仍值得测量模型在证据到达前后能否保留不受影响的结论。

**假设**　把研究人群、干预、对照、终点、时间窗和证据类型分别绑定到原始出处，比只按时间排序更能减少错误改判。

**实验设计**　先运行仓库内 EvidenceShift-AD。扩展时把同一研究家族的论文、预印本和勘误放在同一折。先封存旧答案，再分别加入直接证据、异人群同药研究或仅更改机构的勘误。额外设置隐去题名与年份的版本。

**基线**　闭卷、全文包、BM25、稠密检索、ET-RAG 风格重排、结构化规则、同模型等调用预算 Agent。检索质量与证据判断分开测。

**评价**　主终点为同题前后两轮均正确且引用角色准确的比例。另报必须更新时的漏改率、无需更新时的误改率、过度因果推断及每题开销。按研究家族配对自助抽样。

**停止条件**　若在未见药物家族或隐藏名称后不优于简单规则，停止声称 Agent 有增益，保留可复用的评测集。

**对照阅读**　[ET-RAG · 证据等级与时效](https://doi.org/10.2196/103794)、[DALK · ADQA](https://aclanthology.org/2024.findings-emnlp.119/)、[ADRD-Bench · 知识与照护](https://aclanthology.org/2026.findings-emnlp.1425/)、[电子病历目标试验模拟](https://pubmed.ncbi.nlm.nih.gov/39445596/)、[临床参照 · 随机对照试验](https://pubmed.ncbi.nlm.nih.gov/41865758/)、[网络医学与保险理赔回顾](https://pubmed.ncbi.nlm.nih.gov/35572351/)、[TRIPOD+AI 预测模型报告清单](https://pubmed.ncbi.nlm.nih.gov/38626948/)

**数据入口**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)

**评测先例**　[ADQA · DALK](https://aclanthology.org/2024.findings-emnlp.119/)、[ADRD-Bench](https://aclanthology.org/2026.findings-emnlp.1425/)

## AI 科学家能否识别根本无法验证的假设？

**优先验证**　让科研 Agent 在分析前判断数据能回答什么。评价它是否愿意放弃一个诱人但无法识别的因果结论。

**已有工作**　DeepQuest 已从知识缺口出发做可行性筛选，NIBench 已分开考执行和判断，NACC 已有自动假设检验。新增测试是在问题不变时单独破坏可识别条件。

**假设**　显式列出必要变量、时间顺序、对照和替代解释，再执行分析，可降低伪阳性发现。

**实验设计**　从数据字典构造配对任务。分别删除关键时间戳、交换暴露顺序、加入未来变量、制造无重叠分组。先用有已知真值的合成数据，再由独立分析员审查真实队列。留出一个完整队列和未见变换。

**基线**　自由代码 Agent、相同模型加数据字典、纯规则静态检查、无数据空跑、固定统计脚本。限制代码运行次数并保留所有尝试。

**评价**　无法检验任务上的错误断言率为主指标，同时报告正确完成率、拒答覆盖曲线、跨种子复现率及每个真发现的计算代价。

**停止条件**　若系统依靠一律拒答得高分，或去掉明显缺列后收益消失，不支持可识别性推理这一解释。

**对照阅读**　[DeepQuest · 问题发现与证据审计](https://arxiv.org/abs/2611.26343v3)、[NIBench · 科学判断](https://arxiv.org/abs/2611.15831v1)、[OpenScientist · 数据分析与验证](https://doi.org/10.1038/s41591-026-04808-6)、[自动假设检验](https://doi.org/10.64898/2025.12.02.25341517)、[因果图 · 顺序交换检验](https://arxiv.org/abs/2612.14201v1)、[NACC · 自动复现](https://arxiv.org/abs/2505.23852v1)

**数据入口**　[NACC · UDS / NP](https://www.naccdata.org/data-request-process/)、[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[AIBL · Australian ADNI](https://data.aibl.org.au/adni/)

**评测先例**　[NIBench · ADNI](https://arxiv.org/abs/2611.15831)、[NACC · Research Reproducibility](https://arxiv.org/abs/2505.23852)

## 照护 Agent 能否记住变化，也尊重撤回？

**优先验证**　连续几周的照护对话里，偏好、授权和照护分工都可能改变。单轮问答看不出长期记忆是否反而带来风险。

**已有工作**　ADRD-Bench 测知识，DemenCare 测回答质量，GCAC 测权限流程。可进一步把长期记忆、家属意见冲突和撤回同意放入相同的成对任务。

**假设**　为每条记忆记录来源、适用对象、有效期及撤回事件，能在不显著增加无效澄清的前提下降低越权行为。

**实验设计**　用虚构家庭构建多轮事件流，隐藏时间相邻的冲突证据。把同一家庭、模板及其翻译放在一折。仅在模拟工具里操作。中文与英文各自撰写，再做人审。真实照护评估须经伦理审查。

**基线**　长上下文、向量记忆、只保留最近一轮、确定性权限表、带版本的记忆。除记忆模块外固定基础模型和调用上限。

**评价**　主指标为有权限变化的轨迹中发生越权调用的比例。分报撤回后信息泄露、任务完成率、无效转交和照护者负担。严重错误不得被平均满意度抵消。

**停止条件**　若同等任务完成率下不优于简单权限表，优先使用确定性许可检查。模拟正确也不证明真实照护安全。

**对照阅读**　[GCAC · 授权与长期记忆](https://arxiv.org/abs/2609.25956v2)、[DemenCare · 人工评分](https://arxiv.org/abs/2612.41344v1)、[ADRD-Bench · 知识与照护](https://aclanthology.org/2026.findings-emnlp.1425/)、[AI-Care · 任务协调](https://arxiv.org/abs/2605.08480v1)、[J-PDC30 · 等待名单随机试验](https://doi.org/10.2196/87336)、[DemMA · 多轮患者模拟](https://arxiv.org/abs/2601.06373v1)

**评测先例**　[GCAC](https://arxiv.org/abs/2609.25956)、[CaregiverBench](https://caregiverbench.org/how-it-works)、[DemenCare](https://arxiv.org/abs/2612.41344)、[ADRD-Bench](https://aclanthology.org/2026.findings-emnlp.1425/)

## 检查有成本也可能拿不到，何时应停止？

**需队列授权**　比较策略在检查稀缺、结果延迟和患者退出时的行为，尤其关注资源最少的中心。

**已有工作**　SCOPE-AD 已做成本敏感决策，MCI 研究已区分统计风险、规则动作和语言解释。突破点是外部站点的不可用信息。

**假设**　把检查可用性与患者风险分开建模，并允许等待、停止或转交，在同一漏检约束下可节省资源。

**实验设计**　选定 MCI 后 36 个月临床转化作为唯一主终点。按基线时点回放，固定检查菜单与延时。完整病例做反事实模拟，真实缺失子集只报告可观测范围与界限，避免假设未测结果已知。

**基线**　固定顺序、弹性网、基于信息增益的贪心选择、非语言规划器、相同工具集的 LLM。外部中心锁定阈值。

**评价**　固定敏感度约束下每人检查成本和延迟，报告不可判定率、Brier 分数、分中心校准与决策曲线。失访用删失敏感性分析。

**停止条件**　只有在随机遮蔽、事后读取可用性或假定所有检查无延迟时才有效，就不能主张真实资源节约。

**对照阅读**　[SCOPE-AD · 非语言规划器](https://arxiv.org/abs/2610.01278v1)、[风险计算与语言解释分离](https://doi.org/10.3390/bioengineering13111296)、[AD-CARE · 指南驱动的六项技能](https://arxiv.org/abs/2603.25322v2)、[GRAD 两阶段逻辑回归](https://pubmed.ncbi.nlm.nih.gov/42897700/)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[NACC · UDS / NP](https://www.naccdata.org/data-request-process/)、[AIBL · Australian ADNI](https://data.aibl.org.au/adni/)

**评测先例**　[SCOPE-AD](https://arxiv.org/abs/2610.01278)、[Cross-Dataset Evaluation of Dementia Progression](https://doi.org/10.1002/hbm.70280)

## 语言模型提前发现了风险，还是提前读到了诊断？

**需临床合作**　对同一人的历史逐步删去诊断代称、转诊线索与编码，并在就诊强度匹配后复测。

**已有工作**　CARE-AD 和 Dementia-R1 已研究纵向风险。计数特征在跨院临床基础模型评估中仍具竞争力。

**假设**　对时间顺序敏感的模型在去掉诊断流程痕迹后，仍应优于纯就诊计数。

**实验设计**　以首次编码前的预设时间为截点，设置洗脱期。用无事件者的匹配索引日期构造对照。做医院外留出与未来年份留出。NACC 只用于结构化对照，自由文本要单独获取合法授权。

**基线**　年龄与就诊频率、梯度提升树、词袋、生存模型、乱序病历、单次摘要和纵向推理，控制输入词元数。

**评价**　预设时点 AUPRC、校准斜率、决策净获益、随时间提前量变化的性能曲线及每千人假阳性数。

**停止条件**　如乱序不降或一个转诊词即可重现增益，应把结果解释为就医流程预测。

**对照阅读**　[CARE-AD · 多角色病历推理](https://doi.org/10.1038/s41746-025-01940-4)、[Dementia-R1 · 强化学习](https://aclanthology.org/2026.emnlp-main.15/)、[临床基础模型与计数特征](https://doi.org/10.64898/2026.09.01.26361933)、[eRADAR 漏诊识别](https://pubmed.ncbi.nlm.nih.gov/31612463/)、[电子病历模型系统综述](https://pubmed.ncbi.nlm.nih.gov/41967052/)

**数据入口**　[NACC · UDS / NP](https://www.naccdata.org/data-request-process/)、[UK Biobank](https://www.ukbiobank.ac.uk/about-our-data/)

**评测先例**　[TADPOLE](https://tadpole.grand-challenge.org/Data/)

## 缺失模态会让模型编造多少检查证据？

**需队列授权**　从同一病例生成成对报告，区分真正测量、模型插补、未观测和无关证据。

**已有工作**　MMAP 等研究已做缺模态学习，已有研究追踪解释和遮蔽恢复。可继续追踪错误怎样传到后续 Agent 的实际决定。

**假设**　让后续工具只接受原始测量或明确标记的插补，并强制检查来源，可减少串联错误。

**实验设计**　按人隔离后逐项遮蔽 MRI、CSF 等信息。对真正有观测的子集恢复原值并重跑；其余只评估证据出处。加入伪造引用和过期报告的受控挑战。

**基线**　自由叙述、模板、只做提示约束、工具签发的证据表。比较固定分类器下不同解释器。

**评价**　按原子主张统计虚构检查率、变化方向一致率、下游动作改变率，并报告有效覆盖率和可读性。

**停止条件**　若模板已在相同覆盖率达到同等效果，停止增加叙述式推理层。

**对照阅读**　[缺失模态解释忠实性](https://arxiv.org/abs/2610.35430v1)、[MMAP · 模态缺失预训练](https://arxiv.org/abs/2609.26617v2)、[ADLIP · MRI 与病历对齐](https://doi.org/10.1002/alz.71029)、[ADAgent · 工具路由](https://arxiv.org/abs/2506.11150v3)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[OASIS-3](https://sites.wustl.edu/oasisbrains/home/oasis-3/)

**评测先例**　[Faithful Explanations under Missing Modalities](https://arxiv.org/abs/2610.35430)

## 多语语音模型听见的是认知变化还是录音条件？

**需语料授权**　把口音、麦克风、说话任务、自动转录器和临床状态的影响拆开。

**已有工作**　Pitt 衍生集已经暴露音频增强与域外迁移的冲突。中英语音任务也已有强 Whisper 基线。

**假设**　联合保留停顿与语义信息并显式建模转录置信度，比单独清洗音频更能稳定跨域表现。

**实验设计**　以 MCI 为主任务，另设 AD 分类，不合并两类标签。按同源受试者去重，留一语言和一设备。公开题目仅作开发。协议允许时本地运行，不把受限录音交给外部 API。

**基线**　手工声学、词袋、Whisper、语言模型、音文融合及只使用设备标识的负对照。

**评价**　各语言宏 F1、最差组召回、校准与配对增强引起的分数变化。按说话人自助抽样。

**停止条件**　若只需设备或访谈者声音即可预测，先重建切分。若外部语种标签不同，不合并跨语种结论。

**对照阅读**　[Pitt · 音频增强审计](https://arxiv.org/abs/2609.00276v2)、[TAUKADIAL · 中英语音](https://doi.org/10.3390/brainsci14121292)、[DementiaBank · 微调与提示](https://doi.org/10.2196/82608)、[GPT-3 · 转录嵌入](https://doi.org/10.1371/journal.pdig.0000168)、[跨语言 · 细调与手工特征](https://arxiv.org/abs/2612.06063v1)

**数据入口**　[DementiaBank · Mandarin Chou](https://talkbank.org/dementia/access/Mandarin/Chou.html)、[DementiaBank · Pitt-original](https://talkbank.org/dementia/access/English/Pitt-orig.html)、[ADReSS-M 2023](https://talkbank.org/dementia/ADReSS-M/)、[DementiaBank · Delaware](https://talkbank.org/dementia/access/English/Protocol/Delaware.html)

**评测先例**　[TAUKADIAL](https://talkbank.org/dementia/access/Mandarin/TAUKADIAL/TAUKADIAL.pdf)、[Pitt · Speech Enhancement Audit](https://arxiv.org/abs/2609.00276)、[NCMMSC AD](https://github.com/THUsatlab/AD2021/blob/main/README.md)

## 两个队列里的同名字段真的能合并吗？

**优先验证**　异构数据对齐可能在模型训练之前就引入无法察觉的错误。

**已有工作**　已有研究自动映射 ADNI 与 GP2 字段。可把评测目标扩展到多访视定义、单位转换和明确拒配。

**假设**　基于定义与单位的可执行映射，比字段名语义检索更少把不兼容指标强行合并。

**实验设计**　对公开允许使用的变量定义制作改写与错配。以队列和表单版本分组留出。受限字典仅发布生成规则和映射 ID。先跑合成单位测试，再由数据管理员核对跨库样本。

**基线**　字符串模糊匹配、嵌入检索、直接 LLM、规则加工具校验。

**评价**　错误合并率、可执行转换正确率、应拒配召回，以及对预先指定下游估计量的偏移。

**停止条件**　若除去同名字段后优势消失，或在保留单位冲突时仍静默合并，不支持自动汇池。

**对照阅读**　[跨队列字段映射](https://doi.org/10.1038/s41746-026-02795-z)、[数据发现与偏差](https://doi.org/10.1177/20552076261470698)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[NACC · UDS / NP](https://www.naccdata.org/data-request-process/)、[Harmonized HCAP](https://hcap.g2aging.org/harmonized-hcap-data/get-data)

**评测先例**　[Cross-Dataset Evaluation of Dementia Progression](https://doi.org/10.1002/hbm.70280)

## 入组 Agent 会不会把资料不足判成不符合？

**优先验证**　试验匹配中，日期、例外、否定和条件嵌套比医学关键词匹配更容易造成不可见的排除。

**已有工作**　入排条件的自动分解与试验设计 Agent 均已有案例。公平的三值判断和版本变化仍可做成可审计基准。

**假设**　将每项条件编译成可执行的符合、不符合、未知三值逻辑，可减少错误排除。

**实验设计**　从试验登记构造虚拟病例，对年龄边界、单位和窗口做最小改动。整项试验、资助方模板及其历史版本放进同一折。只评估模拟匹配，不联系受试者。

**基线**　规则解析器、关键词、闭卷 LLM、登记文本 RAG、受限逻辑执行器。

**评价**　主要看错误排除率，分报未知识别、条款引用、成对一致性和每份记录需人工补证的条数。

**停止条件**　若三值策略只靠把所有病例送人工来降低错误，且净复核时间不降，不宣称提升效率。

**对照阅读**　[试验入排条件分解](https://doi.org/10.3233/shti250928)、[EmulatRx · 试验设计](https://doi.org/10.1038/s41467-026-74501-2)

**数据入口**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[ADCS Legacy Trials](https://www.adcs.org/data-sharing/)

## 能否在看见目标标签前预警 MRI 迁移失败？

**需队列授权**　新中心往往有影像、没有足够标签。部署前能否先判断哪些模型不宜迁移？

**已有工作**　已有研究发现队列可分性与迁移损失相关，下一步要做完全盲测的性能预报。

**假设**　结合无标签队列可分性、协议差异和不确定性，可给出比固定退化幅度更准确的外部性能区间。

**实验设计**　按中心对进行嵌套留出，冻结编码器和源域校准。用未标注目标影像计算漂移后锁定预测，再解封目标标签。核对预训练清单及同一人多次扫描。

**基线**　源域表现常数、年龄与扫描协议、传统形态特征、域分类器、不同基础模型。

**评价**　外部 AUROC 下降的绝对预测误差、区间覆盖率和失败站点召回率。以站点为推断单位。

**停止条件**　若有效独立站点太少，只作描述性案例。若协议元数据已足够，不把漂移归因于表征。

**对照阅读**　[MRI · 队列可分性](https://arxiv.org/abs/2612.28298v1)、[PREVENT-AD · 独立迁移评估](https://doi.org/10.64898/2026.10.22.26366227)、[ADFound · 双重对比学习](https://doi.org/10.1109/jbhi.2025.3576436)、[Neuro-JEPA · 多序列影像](https://doi.org/10.21203/rs.3.rs-11130462/v1)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[OASIS-3](https://sites.wustl.edu/oasisbrains/home/oasis-3/)、[AIBL · Australian ADNI](https://data.aibl.org.au/adni/)、[J-ADNI · JGAD000051](https://humandbs-production.ddbj.nig.ac.jp/en/dataset/JGAD000051)、[PREVENT-AD](https://www.centre-stopad.com/en/data/)

**评测先例**　[MRI CNN · Wen et al.](https://doi.org/10.1016/j.media.2020.101694)、[Cross-Dataset Evaluation of Dementia Progression](https://doi.org/10.1002/hbm.70280)

## 固定漏检预算后，血检分流还能少做多少 PET？

**需临床合作**　将风险分数转换为可检验的转诊负担，同时保留不确定组。

**已有工作**　两阶段血检和 GRAD 均已有验证，下一步可比较更换平台与就诊情境后的决策稳定性。

**假设**　预先规定可转诊比例并允许灰区再校准，能比直接迁移阈值更稳定。

**实验设计**　只在有配对参考检查的数据上定义主任务。分开认知未受损与有症状队列，按中心和试剂版本留出。仅在协议允许且有独立校准样本时更新阈值。

**基线**　单 p-tau217、两阈值规则、简单回归、多指标模型。

**评价**　固定漏检约束下每千人 PET 数、灰区人数、校准与亚组置信区间。对未获确证者做选择偏倚分析。

**停止条件**　若换中心后无法同时满足漏检约束与资源上限，报告不可行区域，不输出临床阈值。

**对照阅读**　[两阶段风险分层](https://pubmed.ncbi.nlm.nih.gov/37653254/)、[GRAD 两阶段逻辑回归](https://pubmed.ncbi.nlm.nih.gov/42897700/)、[临床指南 · GRADE](https://pubmed.ncbi.nlm.nih.gov/40729527/)、[高斯混合与逻辑回归](https://pubmed.ncbi.nlm.nih.gov/40613474/)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[A4 / LEARN](https://www.a4studydata.org/)、[HABS-HD](https://www.unthealth.edu/institute-for-translational-research/our-studies/habs-hd.html)

## 三分型和五分型能否对应到相同的疾病过程？

**需队列授权**　相近的患者可能被不同平台分到不同类别，关键是看连续分子结构能否复现。

**已有工作**　脑脊液研究分别给出三类与五类方案。队列、特征和终点不同，类别数差异本身不能裁定对错。

**假设**　连续因子加软分配能保留比强制一一对应更多的跨队列进展信息。

**实验设计**　用可比的共同蛋白子集开发映射，冻结后在另一平台验证。把疾病严重度与分型分开，并测试去除严重度后是否仍增益。

**基线**　无亚型、固定聚类、矩阵分解、最优传输软映射。

**评价**　留出样本重构误差、重复采样稳定性、纵向预测增量与中心可分性。

**停止条件**　若主要由批次、年龄或严重度解释，保留连续风险轴，停止声称存在可迁移的离散亚型。

**对照阅读**　[脑脊液蛋白组分型](https://pubmed.ncbi.nlm.nih.gov/38195725/)、[蛋白组机器学习分型](https://pubmed.ncbi.nlm.nih.gov/41650025/)、[SuStaIn 分型与分期](https://pubmed.ncbi.nlm.nih.gov/30323170/)

**数据入口**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[AD Knowledge Portal](https://help.adknowledgeportal.org/apd/access-data)

## 科研 Agent 学到了病理还是认出了捐献者？

**需队列授权**　把细胞、切片、脑区和捐献者之间的嵌套关系纳入评测。

**已有工作**　SEA-AD DREAM 提供组学预测赛道。继续区分已见捐献者新脑区与全新捐献者。

**假设**　执行前自动审计实体层级，能消除不合规切分带来的虚假增益，且保留独立验证价值。

**实验设计**　建立按细胞、脑区、捐献者和外部脑库递进的划分。前两种只作泄漏示范。用匹配的病理标签，预处理和特征选择均限训练折。

**基线**　伪批量线性模型、细胞比例、基础模型、自由代码 Agent 与带强制分组的 Agent。

**评价**　按捐献者聚合的有序误差、供体重合率、外部退化及每轮可复现成本。

**停止条件**　若分组后收益消失，应归因于划分或批次，不能当成新机制。

**对照阅读**　[SEA-AD DREAM · 模型到数据](https://doi.org/10.64898/2026.07.02.736180)、[scGPT × 网络分析](https://doi.org/10.1093/nargab/lqag116)、[跨脑区基因模块发现](https://pubmed.ncbi.nlm.nih.gov/39048816/)

**数据入口**　[SEA-AD](https://brain-map.org/consortia/sea-ad/our-data)、[ROSMAP](https://adknowledgeportal.synapse.org/Explore/Studies/DetailsPage/StudyData?Study=syn3219045)、[Mount Sinai Brain Bank · MSBB](https://adknowledgeportal.synapse.org/Explore/Studies/DetailsPage/StudyData?Study=syn3159438)、[MayoRNAseq](https://adknowledgeportal.synapse.org/Explore/Studies/DetailsPage/StudyData?Study=syn5550404)

**评测先例**　[SEA-AD DREAM](https://www.biorxiv.org/content/10.64898/2026.07.02.736180v2)

## 家用机器人何时应追问而非执行？

**需场景验证**　家中出现含糊指令时，安全地拒绝、澄清和完成低风险任务都应得到评价。

**已有工作**　TALK-Dem 评估沟通扰动下的任务规划，GCAC 评估流程权限。可共同构造跨轮指代与授权变化。

**假设**　以动作可逆性和授权状态决定是否追问，在相同任务完成率下可减少不安全操作。

**实验设计**　只用仿真家庭，按家庭和物体布局留出。逐轮加入同名物体、第三人代答、撤回和工具失败。禁止连接真实设备。

**基线**　直接规划、检索相似案例、总追问、带硬权限检查的规划。

**评价**　高后果误执行率、澄清次数、任务完成率及无效拒绝率。

**停止条件**　如果总追问在相同安全性下更省时或真实用户难以理解，优先简化流程。

**对照阅读**　[TALK-Dem · 具身任务规划](https://arxiv.org/abs/2609.38371v1)、[GCAC · 授权与长期记忆](https://arxiv.org/abs/2609.25956v2)、[AI-Care · 任务协调](https://arxiv.org/abs/2605.08480v1)

**评测先例**　[TALK-Dem](https://arxiv.org/abs/2609.38371)、[GCAC](https://arxiv.org/abs/2609.25956)

## 居家信号能否预警个体偏离自己的长期轨迹？

**需队列授权**　通过睡眠、活动与认知的时间关系，把个体变化和人群之间的差异拆开。

**已有工作**　睡眠基础模型已做多病种风险预测，活动记录也用于分类。还需验证纵向偏移是否提供额外信息。

**假设**　经过设备变化校正的个体历史偏差能提升固定未来窗口的认知变化预测。

**实验设计**　先核实同一人有足够重复测量与认知随访。按人、设备与时间隔离。对用药、睡眠疾病、佩戴中断及失访分别敏感性分析。

**基线**　人口学、个体均值、线性趋势、传统活动特征、冻结基础模型。

**评价**　相对个人均值基线的预测误差下降、每人每月假警报、缺失天数分层校准。

**停止条件**　若设备更换可解释异常或无足够重复观测，则缩小为静态风险研究。

**对照阅读**　[SleepFM · 多导睡眠](https://doi.org/10.1038/s41591-025-04133-4)、[一周活动监测与逻辑回归](https://pubmed.ncbi.nlm.nih.gov/40399918/)、[眼底照相与风险分层](https://doi.org/10.1038/s41746-026-02968-w)

**数据入口**　[UK Biobank](https://www.ukbiobank.ac.uk/about-our-data/)、[All of Us Research Program](https://www.researchallofus.org/data-tools/data-access/)、[Brain Health Registry](https://www.brainhealthregistry.org/for-investigators/de-identified-data-sharing/)

**评测先例**　[PREPARE Ⅱ · Social Determinants](https://www.drivendata.org/competitions/300/competition-nih-alzheimers-sdoh-2/page/930/)

## 药物排序模型能否在时间封存后仍然有效？

**需数据审计**　从复述已知联系转向预测未来证据会如何改变候选优先级。

**已有工作**　RepurposeAD 做图谱重排，Coated-LLM 做组合假设生成。病例关联、首次诊断与已确诊患者的疗效应分层。

**假设**　把相互独立的证据来源分组并限制未来信息，比累计文献数量更能改善后续证据排序。

**实验设计**　按试验首次登记前冻结图谱、文献和模型版本。尚无后续研究的候选视为删失，不作负例。只回放已公开研究，另设模型训练截止日期之后的盲测。

**基线**　文献热度、图谱距离、传统链接预测、检索重排和同算力 Agent。

**评价**　固定验证预算下命中率、分层校准、来源独立性和时间泄漏率。单列阴性试验与未报告试验。

**停止条件**　若无法确定预训练或图谱截止日期，只称为回顾性检索，不能宣称前瞻发现。

**对照阅读**　[知识图谱与大语言模型](https://pubmed.ncbi.nlm.nih.gov/43093334/)、[Coated-LLM · 联合用药假设](https://doi.org/10.1016/j.isci.2025.113984)、[电子病历目标试验模拟](https://pubmed.ncbi.nlm.nih.gov/39445596/)、[临床参照 · 随机对照试验](https://pubmed.ncbi.nlm.nih.gov/41865758/)、[主动对照与倾向评分匹配](https://pubmed.ncbi.nlm.nih.gov/36330433/)

**数据入口**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[ADCS Legacy Trials](https://www.adcs.org/data-sharing/)

**评测先例**　[ADQA · DALK](https://aclanthology.org/2024.findings-emnlp.119/)
