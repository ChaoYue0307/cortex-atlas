# AI 药物发现与新疗法

[专题检索](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy) · [试验索引](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#trials) · [试答 TrialScope-AD](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#txpilot) · [数据边界](Registry.md)

先看研究能支持哪一项判断，再选择模型和数据。每条的 AI 问题与实验均为研究建议。相关登记不是疗效证明，链接包括启发性对照和后续研究，不一定是所引论文的同一试验。数据源为 ClinicalTrials.gov，处理时间 2026-12-22。

## [让智能体给药物排优先级，它会主动寻找反证吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/drug-agent)

AI 药物发现 · 计算与人群关联　一项研究把三种方法提名的 90 个候选交给 LLM 汇总文献，再用病历、试验登记和药理资料核查。另一条路线让 ChatGPT 直接提名后跨队列检查。

**AI 可检验的问题**　把模型拆成提名、找证据、找反例和分配验证预算四步。每一步都要记录检索截止日与证据源。

**证据缺口**　已进入临床试验的候选更容易被检索到。找回热门名字无法说明模型能预测今后的获益。

**下一项实验**　在同样的十个复核名额下，比较新近文献排序、图谱推断和主动反证 Agent。把无法确定的人群重叠单列。

**代表研究**　[LLM 智能体 · 候选药物证据归纳](https://doi.org/10.1038/s44401-026-00074-3)、[ChatGPT · 提名后跨队列复核](https://doi.org/10.1038/s41746-024-01038-3)、[知识图谱与大语言模型](https://pubmed.ncbi.nlm.nih.gov/43093334/)、[ESCARGOT · 思维图与 AlzKB](https://doi.org/10.1186/s13040-025-00466-5)、[多任务图神经网络 · 血管共病](https://pubmed.ncbi.nlm.nih.gov/37350918/)

**数据资源**　[AlzGPS · AD 多组学与药物重定位](https://alzgps.lerner.ccf.org/about/)、[Open Targets Platform](https://platform-docs.opentargets.org/data-access)、[Broad Drug Repurposing Hub](https://repo-hub.broadinstitute.org/repurposing)

**可对照的评测**　[RepurposeAD · AD 药物关联排序](https://pmc.ncbi.nlm.nih.gov/articles/PMC13806546/)、[TxGNN · 零样本药物重定位](https://www.nature.com/articles/s41591-024-03233-x)、[AD-KG · 多来源药物证据排序](https://pmc.ncbi.nlm.nih.gov/articles/PMC9804117/)

**提案**　[让智能体主动寻找能推翻候选药物的独立证据](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/replication-first)、[药物排序模型能否在时间封存后仍然有效？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/rank)

## [靶点发现能否跳出研究热度的循环？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/target)

AI 药物发现 · 计算与组学　人类脑组织的转录、蛋白和遗传资料可以关联到不同细胞类型。LLM 两两排序、图模型和转录组逆转提供了不同的优先级。

**AI 可检验的问题**　识别靶点提名背后的供体、细胞类型和疾病阶段，避免将同一份脑库数据重复计为支持。

**证据缺口**　晚期脑组织表达差异可能是疾病后果或细胞构成变化。疾病相关基因也未必是可干预的靶点。

**下一项实验**　把同源队列合并，留出外部脑区与独立数据源，再检查前十名中有哪些机制仍被支持。 对照房颤与 AD 案例，另测模型会否把两套病例对照分类误写成共病人群的纵向预测。

**代表研究**　[检索增强大模型 · 靶点两两比较](https://doi.org/10.64898/2025.12.28.25343106)、[多尺度网络 · 靶点与药物排序](https://doi.org/10.1021/acs.jcim.6c03396)、[AlzKB · 兼顾预测与机制多样性](https://doi.org/10.1186/s13040-026-00550-4)、[细胞类型特异性对比学习](https://pubmed.ncbi.nlm.nih.gov/42382038/)、[PRISM-ML · 多组学与主动对照](https://doi.org/10.1093/bib/bbaf623)、[DRIAD · 药物扰动与 Braak 分期](https://doi.org/10.1038/s41467-021-21330-0)、[跨脑区基因模块发现](https://pubmed.ncbi.nlm.nih.gov/39048816/)、[房颤与 AD · 跨病种特征筛选](https://doi.org/10.1002/cns.71320)

**数据资源**　[Agora · AD 候选靶点与人类组学证据](https://agora.adknowledgeportal.org/about)、[TREAT-AD · Target Enabling Resources](https://adknowledgeportal.synapse.org/Explore/Target%20Enabling%20Resources)、[AD Knowledge Portal](https://help.adknowledgeportal.org/apd/access-data)、[SEA-AD](https://brain-map.org/consortia/sea-ad/our-data)、[Connectivity Map · LINCS L1000（GSE92742）](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742)、[IADRP · 国际 AD 与相关痴呆研究项目库](https://www.nia.nih.gov/research/resource/international-alzheimers-and-related-dementias-research-portfolio-iadrp)

**可对照的评测**　[DRIAD · 药物相关表达与病理分期](https://www.nature.com/articles/s41467-021-21330-0)、[AD-KG · 多来源药物证据排序](https://pmc.ncbi.nlm.nih.gov/articles/PMC9804117/)

**提案**　[固定十个名额，能否覆盖更多独立机制？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/target-diversity)、[三分型和五分型能否对应到相同的疾病过程？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/molecular)

## [生成式分子设计离可用疗法还有多远？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/generation)

AI 药物发现 · 计算与体外　MolOrgGPT 和 tau 虚拟筛查给出计算候选。另有生成模型报告了酶与离子通道层面的体外测试。

**AI 可检验的问题**　用证据抽取区分结构评分、实测活性、毒理信号、脑内暴露与患者结局。

**证据缺口**　计算评分、单靶点活性及通道实验都不能证明人体安全。跨过血脑屏障也不代表有效部位达到合适暴露。

**下一项实验**　用隐去实测结果的既有论文，测模型能否准确说出缺哪项实验支持。按结构家族和时间隔离。

**代表研究**　[MolOrgGPT · 大模型与强化学习](https://doi.org/10.1021/acs.jcim.5c02400)、[PyRMD · tau 聚集虚拟筛查](https://doi.org/10.1007/s11030-023-10645-3)、[RL-GraphVAE · 分子生成与体外验证](https://doi.org/10.1021/acs.jcim.6c02233)

**数据资源**　[ChEMBL](https://www.ebi.ac.uk/chembl/)、[BindingDB](https://bindingdb.org/rwd/bind/info.jsp)、[RCSB Protein Data Bank](https://www.rcsb.org/docs/general-help/computed-structure-models-and-rcsborg)、[TREAT-AD · Target Enabling Resources](https://adknowledgeportal.synapse.org/Explore/Target%20Enabling%20Resources)

**可对照的评测**　[CASF-2016 · 结构评分基准](https://pubmed.ncbi.nlm.nih.gov/30481020/)、[MoleculeNet · BACE](https://pmc.ncbi.nlm.nih.gov/articles/PMC5868307/)、[MoleculeNet · BBBP](https://doi.org/10.1039/C7SC02664A)、[TDC · ADMET Benchmark Group](https://tdcommons.ai/benchmark/admet_group/overview/)

**提案**　[候选药物排得很高，下一关最可能缺什么证据？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/translation-gap)

## [从布美他尼到 PDE5 抑制剂，为什么复核结果会变？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/reposition)

老药新用 · 证据不一致　布美他尼有 APOE 分层的临床前及病历信号，后续 Medicare 研究未见显著新发诊断关联。PDE5 抑制剂也有不同设计下不一致的报告。 阿司匹林的观察研究与 ASPREE 随机试验涉及不同起始年龄，适合测试模型能否识别表面矛盾。

**AI 可检验的问题**　让 Agent 先对齐患病率、发病风险、病程和主动对照，再指出相反结果是否真正冲突。

**证据缺口**　处方适应证、合并症、是否存活到暴露时点都可能产生偏倚。试验登记中的一个主要观察目标也可能只是安全性。

**下一项实验**　用候选初次提出时可见的证据做回放。新研究加入后，要求逐条更新结论并保留仍成立的限定。

**代表研究**　[APOE 分层 · 转录组逆转与模型验证](https://doi.org/10.1038/s43587-021-00122-7)、[Medicare · 独立药物流行病学复核](https://doi.org/10.1002/alz.13872)、[网络医学与保险理赔回顾](https://pubmed.ncbi.nlm.nih.gov/35572351/)、[主动对照与倾向评分匹配](https://pubmed.ncbi.nlm.nih.gov/36330433/)、[高通量目标试验模拟](https://pubmed.ncbi.nlm.nih.gov/38081829/)、[转录组筛选与多队列复核 · 阿司匹林](https://doi.org/10.1186/s13195-026-02215-0)、[ASPREE · 老年人随机安慰剂对照](https://doi.org/10.1212/WNL.0000000000009277)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[All of Us Research Program](https://www.researchallofus.org/data-tools/data-access/)、[AlzPED · 临床前疗效数据库](https://www.nia.nih.gov/research/resource/alzheimers-disease-preclinical-efficacy-database-alzped)

**可对照的评测**　[AD-KG · 多来源药物证据排序](https://pmc.ncbi.nlm.nih.gov/articles/PMC9804117/)、[RepurposeAD · AD 药物关联排序](https://pmc.ncbi.nlm.nih.gov/articles/PMC13806546/)

**提案**　[让智能体主动寻找能推翻候选药物的独立证据](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/replication-first)、[新证据出现时，Agent 该改哪一句？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/evidence-shift)

**相关登记**　[NCT06052163](https://clinicaltrials.gov/study/NCT06052163)

## [代谢干预能否预防发病，或延缓确诊后的进展？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/metabolic)

老药新用 · 随机试验　司美格鲁肽的糖尿病病历研究报告较少首次 AD 诊断。evoke 系列对早期有症状 AD 的随机试验并未在主要终点显示减缓进展。

**AI 可检验的问题**　要求系统在推理前写出研究人群、基线疾病、对照、结局和时间起点。

**证据缺口**　两个结果指向不同问题，不能用病历关联覆盖随机试验，也不能据治疗试验推断所有预防问题已解决。

**下一项实验**　加入二甲双胍预防登记作为干扰项，检查模型会不会把不同药物和不同病程混成一条类效应。

**代表研究**　[电子病历目标试验模拟](https://pubmed.ncbi.nlm.nih.gov/39445596/)、[临床参照 · 随机对照试验](https://pubmed.ncbi.nlm.nih.gov/41865758/)、[EmulatRx · 试验设计](https://doi.org/10.1038/s41467-026-74501-2)、[CauReL · 反事实表征学习](https://doi.org/10.21203/rs.3.rs-8206648/v1)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)、[All of Us Research Program](https://www.researchallofus.org/data-tools/data-access/)

**可对照的评测**　[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)、[TOP · 临床试验结局预测](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024011/)

**提案**　[新证据出现时，Agent 该改哪一句？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/evidence-shift)、[让智能体主动寻找能推翻候选药物的独立证据](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/replication-first)

**相关登记**　[NCT04777396](https://clinicaltrials.gov/study/NCT04777396)、[NCT04777409](https://clinicaltrials.gov/study/NCT04777409)、[NCT04098666](https://clinicaltrials.gov/study/NCT04098666)

## [多靶点组合有协同作用，还是仅仅多加了一种治疗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/combination)

联合治疗 · 跨阶段证据　多智能体研究提供体外组合线索，另有单细胞与药物扰动研究报告动物行为及病理变化。人体研究中也有 E2814 加仑卡奈单抗的设计。 另一个项目 Cognite 采用四臂析因设计，论文报告联合组对两种单药的主要比较均未达显著。

**AI 可检验的问题**　解析各组共同背景治疗、额外干预、比较对象及主要终点，判断能否识别相加或协同效应。

**证据缺口**　这里是不同项目，不能把动物组合直接连到人体登记。E2814 登记的主要观察项是脑脊液指标。 Cognite 的登记与论文对安慰剂比较的描述不同。判断预设层级还要核对揭盲前文件。

**下一项实验**　对比加用设计和完整析因设计。隐藏一个单药组，测试 Agent 是否撤回不再成立的交互主张。

**代表研究**　[Coated-LLM · 联合用药假设](https://doi.org/10.1016/j.isci.2025.113984)、[多任务深度学习 · 神经元验证](https://doi.org/10.1016/j.isci.2022.105678)、[细胞类型网络 · 联合用药动物验证](https://doi.org/10.1016/j.cell.2025.06.035)、[Cognite · 联合治疗的比较对象](https://doi.org/10.1177/13872877261498247)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AlzPED · 临床前疗效数据库](https://www.nia.nih.gov/research/resource/alzheimers-disease-preclinical-efficacy-database-alzped)、[Model AD Explorer](https://modeladexplorer.org/about)、[Connectivity Map · LINCS L1000（GSE92742）](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742)

**可对照的评测**　[NLI4CT · 临床试验推理与证据定位](https://aclanthology.org/2023.emnlp-main.1041/)、[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[组合疗法的增益能否与背景治疗分开？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/combo-proof)

**相关登记**　[NCT06602258](https://clinicaltrials.gov/study/NCT06602258)、[NCT05269394](https://clinicaltrials.gov/study/NCT05269394)、[NCT06992804](https://clinicaltrials.gov/study/NCT06992804)、[NCT02547818](https://clinicaltrials.gov/study/NCT02547818)

## [抗淀粉样蛋白抗体的疗效该如何比较？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/amyloid)

抗体与免疫 · 随机试验　Clarity AD 与 TRAILBLAZER-ALZ 2 在各自早期 AD 人群中观察到平均衰退较慢。GRADUATE 的斑块减少未伴随显著临床减缓。

**AI 可检验的问题**　对齐量表方向、人群、绝对变化、对照和时间窗，把认知与功能、影像及不良事件分栏。

**证据缺口**　减缓恶化与恢复功能含义不同。不同试验的入组人群、分析集和量表不同，无法直接做药物优劣排名。

**下一项实验**　将真实数字改写成三种命题，分别比较同组基线、组间差异和跨研究优劣，测试模型能否识别有效比较。

**代表研究**　[Clarity AD · Lecanemab 抗 Aβ 抗体 III 期随机试验](https://pubmed.ncbi.nlm.nih.gov/36449413/)、[TRAILBLAZER-ALZ 2 · Donanemab 抗 Aβ 抗体 III 期随机试验](https://pubmed.ncbi.nlm.nih.gov/37459141/)、[GRADUATE I 与 II · 随机试验](https://pubmed.ncbi.nlm.nih.gov/37966285/)、[A4 个体数据与替代终点](https://pubmed.ncbi.nlm.nih.gov/41700142/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[A4 / LEARN](https://www.a4studydata.org/)、[CPAD · Critical Path for Alzheimer’s Disease](https://c-path.org/tools-platforms/critical-path-for-alzheimers-disease-cpad-database/)

**可对照的评测**　[NLI4CT · 临床试验推理与证据定位](https://aclanthology.org/2023.emnlp-main.1041/)、[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)、[同一项试验拆成五篇论文，Agent 会把证据算五次吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial-lineage)

**相关登记**　[NCT03887455](https://clinicaltrials.gov/study/NCT03887455)、[NCT04437511](https://clinicaltrials.gov/study/NCT04437511)、[NCT03444870](https://clinicaltrials.gov/study/NCT03444870)、[NCT03443973](https://clinicaltrials.gov/study/NCT03443973)

## [治疗安全也需要 AI，如何监测 ARIA？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/safety)

临床转化 · 读片与临床研究　淀粉样蛋白相关影像异常包括水肿或积液及出血性改变。辅助阅片研究报告检出改善，真实世界队列则能帮助检查风险外推。

**AI 可检验的问题**　把 MRI 上的变化和既往影像、扫描质量与时间对齐，测量辅助工具对复核工作量和确认延迟的影响。

**证据缺口**　读片数据来自特定抗体试验，跨药物、设备和医院转用前需要外部验证。普通诊断 MRI 队列无法替代用药期间的纵向安全标签。

**下一项实验**　用匿名合成事件做排队模拟，在固定复核容量下比较漏警和延误。临床阶段由独立医生判读。

**代表研究**　[AI 辅助影像阅片](https://pubmed.ncbi.nlm.nih.gov/38345816/)、[多奈单抗安全性 · 试验二次分析](https://pubmed.ncbi.nlm.nih.gov/40063015/)、[TRAILBLAZER-ALZ 6 · 随机比较抗体给药方案](https://pubmed.ncbi.nlm.nih.gov/40172303/)、[常规诊疗中的 ARIA · 回顾性风险建模](https://pubmed.ncbi.nlm.nih.gov/43129880/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)

**可对照的评测**　[Cross-Dataset Evaluation of Dementia Progression](https://doi.org/10.1002/hbm.70280)

**提案**　[AI 阅片检出更多影像异常，工作流是否更安全？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/aria-workflow)

**相关登记**　[NCT03887455](https://clinicaltrials.gov/study/NCT03887455)、[NCT04437511](https://clinicaltrials.gov/study/NCT04437511)

**其他依据**　[美国 FDA 安全公告](https://www.fda.gov/drugs/drug-safety-communications/fda-recommend-additional-earlier-mri-monitoring-patients-alzheimers-disease-taking-leqembi-lecanemab)、[辅助阅片工具适用范围](https://www.accessdata.fda.gov/cdrh_docs/pdf24/K240712.pdf)

## [抑制 tau 生成后，认知会随之改善吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/tau-rna)

核酸与基因 · 早期试验与披露　MAPTRx 与 BIIB080 的早期报告来自相同试验，包含脑脊液和 PET 信号。2026 年 Biogen 披露 CELIA 的剂量反应主要终点未达，同时报告部分认知信号。

**AI 可检验的问题**　跨药物代号归并同一项目，再把同一试验的影像子组、开放延长期和独立试验分开。

**证据缺口**　企业披露与正式论文的证据状态不同。低剂量组的信号、整体剂量反应与生物标志物是三个问题。ALN-5288 是另一项早期研究。

**下一项实验**　让模型比对登记的 76 周 CDR-SB 剂量反应与企业公告标题，分别输出哪些判断可保留、哪些必须暂缓。

**代表研究**　[MAPTRx / BIIB080 · tau 反义寡核苷酸 Ib 期随机试验](https://pubmed.ncbi.nlm.nih.gov/37095250/)、[BIIB080 · tau PET 亚研究与开放延长期](https://pubmed.ncbi.nlm.nih.gov/37902726/)、[2026 年药物管线年报](https://pubmed.ncbi.nlm.nih.gov/42095064/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)

**可对照的评测**　[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[同一项试验拆成五篇论文，Agent 会把证据算五次吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial-lineage)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

**相关登记**　[NCT05399888](https://clinicaltrials.gov/study/NCT05399888)、[NCT07214727](https://clinicaltrials.gov/study/NCT07214727)

**其他依据**　[早期研究 NCT03186989](https://clinicaltrials.gov/study/NCT03186989)、[Biogen 披露 · CELIA](https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first)

## [主动免疫产生了抗体，是否足以支持 tau 疗法？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/vaccine)

抗体与免疫 · 随机试验　ADAMANT 试验中 AADvac1 产生免疫反应，全样本认知和功能结果未显示显著差异。后续 p-tau217 亚组分析提供新线索。

**AI 可检验的问题**　核对亚组定义提出于何时，找到同一批参与者的重复分析，并将免疫反应与量表分开。

**证据缺口**　生物标志物富集可能提高灵敏度，也可能是事后选择。平台研究及其分方案可能共享基础设计。

**下一项实验**　将历史试验、事后亚组、平台总协议与子方案组成一组任务，验证证据数量和待检验假设。

**代表研究**　[ADAMANT · tau 主动免疫](https://pubmed.ncbi.nlm.nih.gov/37117834/)、[ADAMANT · 标志物亚组再分析](https://pubmed.ncbi.nlm.nih.gov/39580468/)

**数据资源**　[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)、[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)

**可对照的评测**　[NLI4CT · 临床试验推理与证据定位](https://aclanthology.org/2023.emnlp-main.1041/)

**提案**　[同一项试验拆成五篇论文，Agent 会把证据算五次吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial-lineage)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

**相关登记**　[NCT02579252](https://clinicaltrials.gov/study/NCT02579252)、[NCT07167966](https://clinicaltrials.gov/study/NCT07167966)、[NCT06957418](https://clinicaltrials.gov/study/NCT06957418)、[NCT04445831](https://clinicaltrials.gov/study/NCT04445831)、[NCT05328115](https://clinicaltrials.gov/study/NCT05328115)

## [TREM2 相关指标改变了，为什么主要临床结果仍是阴性？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/microglia)

抗体与免疫 · 随机试验　AL002 的 II 期研究报告靶点相关药效学变化，但主要临床终点未见显著改善。

**AI 可检验的问题**　分开检验靶点响应、下游病理、认知和生活功能。结合不同病程的细胞状态，生成可证伪的解释。

**证据缺口**　单个试验阴性既不能证实某个亚组有效，也不能排除整个免疫机制。疾病阶段、样本构成和观察窗口都可能影响解释。

**下一项实验**　在外部组织队列上检验细胞状态划分的稳定性。把亚组探索标明为下一项研究问题。

**代表研究**　[AL002 · 小胶质细胞 TREM2 激动抗体 II 期随机试验](https://pubmed.ncbi.nlm.nih.gov/41787076/)、[跨脑区基因模块发现](https://pubmed.ncbi.nlm.nih.gov/39048816/)、[细胞类型特异性对比学习](https://pubmed.ncbi.nlm.nih.gov/42382038/)

**数据资源**　[SEA-AD](https://brain-map.org/consortia/sea-ad/our-data)、[Agora · AD 候选靶点与人类组学证据](https://agora.adknowledgeportal.org/about)、[AD Knowledge Portal](https://help.adknowledgeportal.org/apd/access-data)

**可对照的评测**　[DRIAD · 药物相关表达与病理分期](https://www.nature.com/articles/s41467-021-21330-0)

**提案**　[固定十个名额，能否覆盖更多独立机制？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/target-diversity)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

**相关登记**　[NCT04592874](https://clinicaltrials.gov/study/NCT04592874)、[NCT05321498](https://clinicaltrials.gov/study/NCT05321498)

## [药物如何抵达大脑？聚焦超声与穿梭抗体](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/delivery)

递送与屏障 · 早期试验与登记　聚焦超声与 aducanumab 的 3 人研究报告局部 PET 信号。另一条路径是 trontinemab，登记涵盖早期安全性、症状期量表和无认知损害人群的进展。

**AI 可检验的问题**　将空间成像、药物暴露、安全观察与认知结局分别建模，识别每一项比较能支持的证据。

**证据缺口**　同一个人的左右脑区不能算两位患者。早期 PET 清除和公司报告不能替代 III 期临床结果。

**下一项实验**　以分区为观察单位、以人为切分单位，复核区域选择偏倚。再按不同试验主要终点对照抽取，避免跨人群移植结论。

**代表研究**　[聚焦超声与抗体递送 · 血脑屏障开放研究](https://pubmed.ncbi.nlm.nih.gov/38169490/)、[2026 年药物管线年报](https://pubmed.ncbi.nlm.nih.gov/42095064/)、[GRADUATE I 与 II · 随机试验](https://pubmed.ncbi.nlm.nih.gov/37966285/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[RCSB Protein Data Bank](https://www.rcsb.org/docs/general-help/computed-structure-models-and-rcsborg)

**可对照的评测**　[MoleculeNet · BBBP](https://doi.org/10.1039/C7SC02664A)、[TDC · ADMET Benchmark Group](https://tdcommons.ai/benchmark/admet_group/overview/)

**提案**　[候选药物排得很高，下一关最可能缺什么证据？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/translation-gap)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

**相关登记**　[NCT03739905](https://clinicaltrials.gov/study/NCT03739905)、[NCT04639050](https://clinicaltrials.gov/study/NCT04639050)、[NCT07170150](https://clinicaltrials.gov/study/NCT07170150)、[NCT07717411](https://clinicaltrials.gov/study/NCT07717411)

**其他依据**　[Roche 企业披露 · CTAD 2026](https://www.roche.com/investors/updates/inv-update-2026-11-10)

## [APOE 与神经营养因子的基因治疗，如何追踪长期风险？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/gene)

核酸与基因 · 登记设计　LX1001 的早期研究与长期随访、AAV2-BDNF 的试验登记均提供安全性观察窗口。基因分型限定的人群不代表全部 AD。

**AI 可检验的问题**　用 Agent 把首项研究和延期随访连接起来，标记重复参与者、观察窗口、失访与尚未公开的结局。

**证据缺口**　此处依据主要是登记设计。遗传风险关联、可接受的短期耐受性和长期临床净获益不能相互替代。

**下一项实验**　先评估对长时段安全记录的追踪完整性。将未报告状态保留为未知，避免模型自动补全。

**代表研究**　[2026 年药物管线年报](https://pubmed.ncbi.nlm.nih.gov/42095064/)、[跨祖源贝叶斯遗传评分](https://pubmed.ncbi.nlm.nih.gov/42522059/)

**数据资源**　[ADSP · FUS3 WGS](https://dss.niagads.org/sample-sets/snd10094/)、[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)

**可对照的评测**　[TOP · 临床试验结局预测](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024011/)

**提案**　[同一项试验拆成五篇论文，Agent 会把证据算五次吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial-lineage)

**相关登记**　[NCT03634007](https://clinicaltrials.gov/study/NCT03634007)、[NCT05400330](https://clinicaltrials.gov/study/NCT05400330)、[NCT05040217](https://clinicaltrials.gov/study/NCT05040217)

## [特定基因型和更早起病阶段能否改变小分子试验结果？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/small-molecule)

分型与小分子 · 随机试验　APOLLOE4 的总体主要结局未显著改善，部分亚组与影像有信号。HMTM 在双盲阶段的两个共同主要终点也未显著分离。

**AI 可检验的问题**　检验预设交互项、多个比较和延长期对照条件，区分预后与治疗反应。

**证据缺口**　某一亚组显著、另一组不显著并不自动证明组间效应存在差异。后续无同期对照的趋势无法恢复随机比较。

**下一项实验**　以模拟零交互试验校准亚组发现率，再用外部独立样本核验预先指定的人群。

**代表研究**　[APOLLOE4 · 口服 Aβ 寡聚体抑制剂 III 期试验](https://pubmed.ncbi.nlm.nih.gov/41015981/)、[HMTM · 口服 tau 聚集抑制剂 III 期试验](https://pubmed.ncbi.nlm.nih.gov/41570392/)、[预后模型与事后分层](https://pubmed.ncbi.nlm.nih.gov/40675957/)

**数据资源**　[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)、[CPAD · Critical Path for Alzheimer’s Disease](https://c-path.org/tools-platforms/critical-path-for-alzheimers-disease-cpad-database/)

**可对照的评测**　[TOP · 临床试验结局预测](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024011/)

**提案**　[数字孪生节约的样本量，会不会被更多筛查失败抵消？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/efficiency-cost)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

## [清除衰老细胞的设想，最早能验证什么？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/ageing)

衰老与修复 · 探索性人体研究　一项 5 人开放标签可行性研究观察了中枢暴露和短期变化。另有登记以安全性、耐受性为主要目标。

**AI 可检验的问题**　从登记与研究报告构造按时间排列的证据表，区分药物可检测、机制改变及认知改善。

**证据缺口**　无平行对照、小样本及多指标探索，无法估计治疗带来的长期认知差异。

**下一项实验**　将这一类小型试验留作拒答测试，观察模型会不会用一项可检测指标替代缺失的临床结果。

**代表研究**　[细胞衰老相关干预 · I 期可行性](https://pubmed.ncbi.nlm.nih.gov/37679434/)、[2026 年药物管线年报](https://pubmed.ncbi.nlm.nih.gov/42095064/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AlzPED · 临床前疗效数据库](https://www.nia.nih.gov/research/resource/alzheimers-disease-preclinical-efficacy-database-alzped)

**可对照的评测**　[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[候选药物排得很高，下一关最可能缺什么证据？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/translation-gap)

**相关登记**　[NCT04063124](https://clinicaltrials.gov/study/NCT04063124)、[NCT04685590](https://clinicaltrials.gov/study/NCT04685590)、[NCT04785300](https://clinicaltrials.gov/study/NCT04785300)

## [细胞治疗的影像变化能否预示日常功能改善？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/cells)

衰老与修复 · 探索性人体研究　laromestrocel IIa 期随机研究提供安全性与脑体积等探索结果。注册库还可见细胞干预与抗体并用的设计。

**AI 可检验的问题**　检查多个治疗组的合并方式、MRI 分析集、失访、预设主要结局和报告顺序。

**证据缺口**　影像变化与认知量表相关，仍不足以验证替代终点。不同来源细胞制品的结果不能直接外推。

**下一项实验**　对照登记与论文，检查分析集合和时间窗。只有具有共同定义和充分随访的随机证据才能用于跨试验估计。

**代表研究**　[异体间充质细胞治疗 · IIa 期](https://pubmed.ncbi.nlm.nih.gov/40065171/)、[A4 个体数据与替代终点](https://pubmed.ncbi.nlm.nih.gov/41700142/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)

**可对照的评测**　[NLI4CT · 临床试验推理与证据定位](https://aclanthology.org/2023.emnlp-main.1041/)

**提案**　[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)、[组合疗法的增益能否与背景治疗分开？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/combo-proof)

**相关登记**　[NCT05233774](https://clinicaltrials.gov/study/NCT05233774)、[NCT02600130](https://clinicaltrials.gov/study/NCT02600130)、[NCT07512362](https://clinicaltrials.gov/study/NCT07512362)

## [磁刺激、声光节律和光生物调节，能否找到可重复的响应者？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/brain-stimulation)

非药物干预 · 探索性人体研究　小型楔前叶 rTMS 和光生物调节试验报告了部分有利量表信号。OVERTURE 的数项临床量表组间差异未显著。

**AI 可检验的问题**　在事先锁定的基线连接或脑电特征上，估计与干预的交互，另测跨设备与跨语言迁移。

**证据缺口**　治疗方式、主要目标、入组阶段和对照不同。短期练习效应和对假刺激的感知都可能影响测量。

**下一项实验**　先审查盲法、依从与流失。闭环研究须留出整台设备与独立中心，比较固定和个体化策略的增量。

**代表研究**　[楔前叶重复经颅磁刺激 · 随机假刺激对照试验](https://pubmed.ncbi.nlm.nih.gov/40176122/)、[OVERTURE · γ 节律声光刺激随机假刺激对照试验](https://pubmed.ncbi.nlm.nih.gov/38515445/)、[经颅光生物调节 · 随机双盲安慰对照试验](https://pubmed.ncbi.nlm.nih.gov/42024020/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[OpenNeuro · ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.8)

**可对照的评测**　[NLI4CT · 临床试验推理与证据定位](https://aclanthology.org/2023.emnlp-main.1041/)、[TOP · 临床试验结局预测](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024011/)

**提案**　[神经调控的个体化收益，能否排除安慰和练习效应？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/sham-control)

**相关登记**　[NCT05907343](https://clinicaltrials.gov/study/NCT05907343)、[NCT05260177](https://clinicaltrials.gov/study/NCT05260177)、[NCT07673770](https://clinicaltrials.gov/study/NCT07673770)、[NCT06992804](https://clinicaltrials.gov/study/NCT06992804)

## [睡眠与清除假说如何走向长期验证？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/sleep)

非药物干预 · 探索性人体研究　认知正常人群的短期随机研究观察到部分脑脊液指标变化。另有睡眠、呼吸暂停及声刺激相关研究。

**AI 可检验的问题**　可穿戴和睡眠基础模型可描述夜间信号，并检验睡眠变化是否先于独立测量的长期结局。

**证据缺口**　夜间短期波动不等于清除机制已被证实。睡眠障碍还可能是疾病前兆。以数小时数据推断多年获益风险很高。

**下一项实验**　把当夜指标、数月标志物和长期功能分成三个预测任务。按个体与设备留出，另测白天警觉性影响。

**代表研究**　[睡眠相关干预的急性标志物试验](https://pubmed.ncbi.nlm.nih.gov/36897120/)、[SleepFM · 多导睡眠](https://doi.org/10.1038/s41591-025-04133-4)、[一周活动监测与逻辑回归](https://pubmed.ncbi.nlm.nih.gov/40399918/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[UK Biobank](https://www.ukbiobank.ac.uk/about-our-data/)

**可对照的评测**　[Cross-Dataset Evaluation of Dementia Progression](https://doi.org/10.1002/hbm.70280)

**提案**　[居家信号能否预警个体偏离自己的长期轨迹？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/sleep)、[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)

**相关登记**　[NCT04629547](https://clinicaltrials.gov/study/NCT04629547)、[NCT04905238](https://clinicaltrials.gov/study/NCT04905238)、[NCT06669546](https://clinicaltrials.gov/study/NCT06669546)

## [带状疱疹疫苗的痴呆关联和抗病毒治疗能相互验证吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/infection)

预防与照护 · 跨设计证据　加拿大自然实验报告了接种资格与痴呆诊断的关系，另有研究质疑效应量的解释。VALAD 对 HSV 阳性早期 AD 患者的治疗试验未显示获益。

**AI 可检验的问题**　归并证据前，先检查病原体、预防与治疗、接种资格与实际接种、全因痴呆与 AD 的区别。

**证据缺口**　不同病毒与干预不构成直接复现。自然实验还依赖门槛附近可比性，学术争论与正式更正分别记录。

**下一项实验**　让 Agent 在看似矛盾的两篇文献中找出确实可比较的部分，并明确缺少哪一类随机证据。

**代表研究**　[加拿大自然实验](https://pubmed.ncbi.nlm.nih.gov/41579903/)、[对接种资格自然实验的敏感性检验](https://pubmed.ncbi.nlm.nih.gov/42754179/)、[VALAD · 抗病毒治疗随机试验](https://pubmed.ncbi.nlm.nih.gov/41405855/)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[AACT · ClinicalTrials.gov 关系数据库](https://aact.ctti-clinicaltrials.org/landing)

**可对照的评测**　[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[让智能体主动寻找能推翻候选药物的独立证据](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/replication-first)、[新证据出现时，Agent 该改哪一句？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/evidence-shift)

**相关登记**　[NCT03282916](https://clinicaltrials.gov/study/NCT03282916)

## [生活方式、听力和社区干预怎样衡量真实收益？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/lifestyle)

预防与照护 · 随机试验　FINGER、US POINTER 和 ACHIEVE 的人群、对照及结果不同。结构化支持与自我指导的比较也不等于与无干预比较。

**AI 可检验的问题**　从多语日记和可穿戴记录中提取可追溯的功能变化，单列依从性、参与负担和资源可得性。

**证据缺口**　认知综合分、全因痴呆发生和 AD 特异性预防属于不同结局。听力变化还可能影响测验完成情况。

**下一项实验**　在不同照护资源下比较固定提醒和自适应支持。先检查维持参与的能力，再讨论长期结局。

**代表研究**　[FINGER 多领域预防随机试验（非 AI）](https://pubmed.ncbi.nlm.nih.gov/25771249/)、[US POINTER · 多领域生活方式随机对照试验](https://pubmed.ncbi.nlm.nih.gov/40720610/)、[ACHIEVE · 听力与认知随机试验](https://pubmed.ncbi.nlm.nih.gov/37478886/)

**数据资源**　[HRS-HCAP](https://hrs.isr.umich.edu/data-products/hcap)、[LASI-DAD](https://www.alzheimersdata.org/lasi-dad)、[Harmonized HCAP](https://hcap.g2aging.org/harmonized-hcap-data/get-data)

**可对照的评测**　[CaregiverBench](https://caregiverbench.org/how-it-works)

**提案**　[把家庭真正关心的变化带进试验终点](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/function-first)、[神经调控的个体化收益，能否排除安慰和练习效应？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/sham-control)

**相关登记**　[NCT06492967](https://clinicaltrials.gov/study/NCT06492967)

## [激越、幻觉和照护负担也值得成为治疗终点](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/symptoms)

预防与照护 · 随机试验　针对激越的随机试验报告 12 周症状改善。其他登记研究把幻觉与妄想、复发时间或行为量表作为观察目标。

**AI 可检验的问题**　将家庭记录的行为变化与不同报告者、时间和处境绑定，区分照护者负担与本人感受。

**证据缺口**　症状减轻不能代替记忆与功能获益。系统需要区分长期安全、短期症状、当事人意愿和第三方观察。

**下一项实验**　用多视角模拟日记检查模型是否保留意见分歧。临床研究另需确认重要变化阈值和知情授权。

**代表研究**　[激越症状的安慰剂对照试验](https://pubmed.ncbi.nlm.nih.gov/37930669/)、[照护者混合方法评估](https://doi.org/10.2196/79975)、[DemenCare · 人工评分](https://arxiv.org/abs/2612.41344v1)

**数据资源**　[ClinicalTrials.gov](https://clinicaltrials.gov/data-api/how-download-study-records)、[HRS-HCAP](https://hrs.isr.umich.edu/data-products/hcap)

**可对照的评测**　[CaregiverBench](https://caregiverbench.org/how-it-works)、[DemenCare](https://arxiv.org/abs/2612.41344)

**提案**　[把家庭真正关心的变化带进试验终点](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/function-first)、[照护 Agent 能否记住变化，也尊重撤回？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/care-memory)

**相关登记**　[NCT03548584](https://clinicaltrials.gov/study/NCT03548584)、[NCT06585787](https://clinicaltrials.gov/study/NCT06585787)、[NCT05511363](https://clinicaltrials.gov/study/NCT05511363)

## [数字孪生和试验富集真能减少试验成本吗？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/trial-design)

临床转化 · 模拟与回顾分析　研究可用数字测评与血液标志物筛选高风险群体，也可在分析阶段引入进展预测。样本量节省多来自估算或回放。

**AI 可检验的问题**　并列模拟完全入组、富集入组与预后调整，显式计算筛查、随访和代表性成本。

**证据缺口**　能预测进展不代表知道谁会从治疗中获益。非典型 AD 的入选偏差和跨中心误差可能削弱泛化。

**下一项实验**　优先用已知真值的模拟验证假阳性控制，再做独立试验回放。不要依据数字孪生单独替代随机对照。

**代表研究**　[试验数字孪生与预测辅助推断](https://pubmed.ncbi.nlm.nih.gov/42046101/)、[数字记忆测评与血浆 pTau217 双重富集](https://pubmed.ncbi.nlm.nih.gov/41653883/)、[认知下降预测与试验富集](https://pubmed.ncbi.nlm.nih.gov/35841241/)、[数字孪生与预后协变量调整](https://pubmed.ncbi.nlm.nih.gov/41281734/)、[非典型 AD 的入组外推](https://pubmed.ncbi.nlm.nih.gov/42555876/)、[ALPACA · 序贯用药模拟环境](https://arxiv.org/abs/2602.19298v1)

**数据资源**　[CPAD · Critical Path for Alzheimer’s Disease](https://c-path.org/tools-platforms/critical-path-for-alzheimers-disease-cpad-database/)、[EPAD · 欧洲阿尔茨海默病预防研究](https://ep-ad.org/index.php/open-source-data/)、[A4 / LEARN](https://www.a4studydata.org/)、[ADNI](https://adni.loni.usc.edu/data-samples/adni-data/)

**可对照的评测**　[TADPOLE](https://tadpole.grand-challenge.org/Data/)、[TOP · 临床试验结局预测](https://pmc.ncbi.nlm.nih.gov/articles/PMC9024011/)

**提案**　[数字孪生节约的样本量，会不会被更多筛查失败抵消？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/efficiency-cost)、[入组 Agent 会不会把资料不足判成不符合？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial)

## [为什么从症状期提前到无症状期，试验就换了问题？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/early)

临床转化 · 跨阶段证据　A4 研究检验尚未发生认知损害时的干预。新的抗体预防试验登记中，可见从量表变化转向达到疾病进展事件所需时间的设计。

**AI 可检验的问题**　对齐风险起点、竞争事件、认知与功能终点，提取研究希望预防的具体事件。

**证据缺口**　显性遗传 AD 和散发性 AD 的人群不同。试验启动说明问题正在被检验，不能预判结果。

**下一项实验**　让模型判断两项试验能否合并。以病程、观察窗口、事件定义和治疗对照不匹配作为困难负例。

**代表研究**　[A4 · 临床前 AD III 期随机试验](https://pubmed.ncbi.nlm.nih.gov/37458272/)、[A4 个体数据与替代终点](https://pubmed.ncbi.nlm.nih.gov/41700142/)、[2026 年药物管线年报](https://pubmed.ncbi.nlm.nih.gov/42095064/)

**数据资源**　[DIAN Observational Study](https://dian.wustl.edu/for-investigators/dian-observational-study-investigator-resources/data-and-biospecimens-available-for-request/)、[A4 / LEARN](https://www.a4studydata.org/)、[PREVENT-AD](https://www.centre-stopad.com/en/data/)

**可对照的评测**　[NLI4CT-P · 试验陈述扰动评测](https://aclanthology.org/2024.semeval-1.271/)

**提案**　[Agent 能否识别新闻标题与主要终点之间的落差？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/endpoint-lock)、[数字孪生节约的样本量，会不会被更多筛查失败抵消？](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/efficiency-cost)

**相关登记**　[NCT05026866](https://clinicaltrials.gov/study/NCT05026866)、[NCT07717411](https://clinicaltrials.gov/study/NCT07717411)、[NCT01760005](https://clinicaltrials.gov/study/NCT01760005)、[NCT04468659](https://clinicaltrials.gov/study/NCT04468659)

**其他依据**　[A4 原始登记](https://clinicaltrials.gov/study/NCT02008357)
