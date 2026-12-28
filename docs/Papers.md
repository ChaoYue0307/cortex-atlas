# 精选文献与解读边界

每条关联原始出处。预印本按所引版本解读。

## 药物与试验

### [Multiscale Topological Transcriptomic Analysis for Alzheimer's Disease Drug Repurposing](https://doi.org/10.1021/acs.jcim.6c03396)

J Chem Inf Model · 2026 · 研究 · 基础研究

**多尺度网络 · 靶点与药物排序**　研究者从 8 个 AD 转录组数据集提名 67 个关键基因，其中 5 个靶点有可用于训练的活性数据。研究据此筛查现有药物，产生待测候选。

**解读边界**　从疾病网络到活性模型，证据只覆盖部分靶点。对接构象无法确认实际结合、脑内暴露或安全性。

### [Generative AI-Assisted Molecular Design of AChEIs](https://doi.org/10.1021/acs.jcim.6c02233)

J Chem Inf Model · 2026 · 研究 · 基础研究

**RL-GraphVAE · 分子生成与体外验证**　针对 AD 对症治疗相关的乙酰胆碱酯酶，生成模型提出候选。作者报告一种候选具有酶抑制活性，体外对 hERG 通道的抑制弱于参照药物。

**解读边界**　单项离子通道结果不足以确定人体心脏安全性。酶活性也不能回答能否改善认知或延缓病程。

### [A biology-based quality-diversity algorithm for drug repurposing in Alzheimer's disease using automated machine learning](https://doi.org/10.1186/s13040-026-00550-4)

BioData Min · 2026 · 研究 · 基础研究

**AlzKB · 兼顾预测与机制多样性**　研究把图神经网络与自动机器学习结合，按机制差异保留多组候选。多次运行能找回已知药物与基因的关系，也将潜在环境风险因素排在前列。

**解读边界**　关联方向决定候选的含义。强关联可能指向危险暴露，排名本身无法区分保护与损害。

### [Bridging the computational-experimental gap: leveraging large language model to prioritize Alzheimer's therapeutics based on comparison of learning models](https://doi.org/10.1038/s44401-026-00074-3)

Npj Health Syst · 2026 · 研究 · 基础研究

**LLM 智能体 · 候选药物证据归纳**　三种模型在知识图谱上合计提名 90 种药物。智能体汇总论文证据，研究者再用患者队列、试验注册和药理评阅核对候选。

**解读边界**　注册记录只能说明有人研究过该药。找回既有治疗与发现新疗效是两种任务，论文未提供新候选的体内疗效验证。

### [ALPACA: A Reinforcement Learning Environment for Medication Repurposing and Treatment Optimization in Alzheimer's Disease](https://arxiv.org/abs/2602.19298v1)

arXiv · 2026 · 预印本 · 基础研究

**ALPACA · 序贯用药模拟环境**　研究用 ADNI 纵向资料学习给定用药下的病程变化。在这个模拟环境里，强化学习策略的记忆相关指标优于模拟的不治疗与模仿临床行为两种基线。

**解读边界**　策略和评估都依赖学习出的转移模型。患者用药选择中的混杂、模拟误差和罕见不良事件都可能改变排序。

### [MolOrgGPT: De Novo Generation via Large Language Models and Reinforcement Learning](https://doi.org/10.1021/acs.jcim.5c02400)

J Chem Inf Model · 2026 · 研究 · 基础研究

**MolOrgGPT · 大模型与强化学习**　通用分子生成框架以 AD 相关蛋白为案例，按计算预测的结合表现筛选生成分子，并分析排名靠前的结合构象。

**解读边界**　论文主要检验模型能否提出符合计算指标的候选。真实活性、脑内可达性及人体获益仍待独立验证。

### [Large Language Model-Driven Prioritization of Alzheimer’s Disease Drug Targets Across Multidimensional Criteria](https://doi.org/10.64898/2025.12.28.25343106)

medRxiv · 2025 · 预印本 · 基础研究

**检索增强大模型 · 靶点两两比较**　作者在 522 个有高质量化学探针的 AD 相关靶点上比较排序策略。两两比较在六项标准中的五项优于逐项打分，安全性和竞争格局仍难评估。

**解读边界**　样本偏向已有工具与研究积累的靶点。检索能找到已知临床进展，因此找回成熟靶点的成绩不能外推到新靶点。

### [CauReL: Dynamic Counterfactual Learning for Precision Drug Repurposing in Alzheimer's Disease](https://doi.org/10.21203/rs.3.rs-8206648/v1)

Research Square · 2025 · 预印本 · 临床AD

**CauReL · 反事实表征学习**　研究使用 OneFlorida+ 与 All of Us 的 28,605 名 MCI 患者数据，联合估计 AD 诊断风险和转化时间，探索不同患者群体的用药关联。

**解读边界**　表征平衡仅能处理可测量的差异。个体在另一种用药下的结局无法直接观测，亚组获益需要独立验证。

### [Integrating explainable artificial intelligence with multiomics systems biology and electronic health record data mining for personalized drug repurposing in Alzheimer's disease](https://doi.org/10.1093/bib/bbaf623)

Brief Bioinform · 2025 · 研究 · 临床AD

**PRISM-ML · 多组学与主动对照**　作者用 2,105 份脑样本的组学资料定位候选基因，再从知识图谱选出六种已获批药物。理赔分析发现其中一种药物相对同类对照与较低的 AD 诊断率相关。

**解读边界**　比较同类药物有助于控制适应证差异，仍可能受处方选择、用药时长与就诊频率影响。该关联不支持直接用药。

### [Drug repurposing for Alzheimer's disease using a graph-of-thoughts based large language model to infer drug-disease relationships in a comprehensive knowledge graph](https://doi.org/10.1186/s13040-025-00466-5)

BioData Min · 2025 · 研究 · 基础研究

**ESCARGOT · 思维图与 AlzKB**　研究对比五种药物重定位策略，涵盖通用图模型、AD 专用图谱与大语言模型。作者报告在 AlzKB 上加入思维图推理后，药物与疾病关系推断表现进一步改善。

**解读边界**　图谱或模型训练数据可能已包含待测关系。要检验发现能力，需要按时间截断证据，并排除已有关系的同义表述。

### [Cell-type-directed network-correcting combination therapy for Alzheimer's disease](https://doi.org/10.1016/j.cell.2025.06.035)

Cell · 2025 · 研究 · AD病理

**细胞类型网络 · 联合用药动物验证**　研究整合单细胞转录组、药物扰动与临床记录，提出分别作用于神经元和胶质细胞表达网络的组合。在同时有 Aβ 与 tau 沉积的小鼠中，组合组的记忆和病理指标优于单药及对照组。

**解读边界**　记忆表现与网络变化都来自动物模型。人体长期合用时的毒性、耐受性和临床效果仍未确定。

### [Pharmacoepidemiology evaluation of bumetanide as a potential candidate for drug repurposing for Alzheimer's disease](https://doi.org/10.1002/alz.13872)

Alzheimers Dement · 2024 · 研究 · 临床AD

**Medicare · 独立药物流行病学复核**　研究在 833,561 名 Medicare 受益人中考虑布美他尼的使用时长，未发现用药与首次 AD 诊断风险之间存在显著关联。

**解读边界**　此前的病历分析考察患病率，本研究考察首次诊断。总体队列的结果无法单独判定 APOE ε4 携带者是否存在不同效应。

### [Leveraging generative AI to prioritize drug repurposing candidates for Alzheimer's disease with real-world clinical validation](https://doi.org/10.1038/s41746-024-01038-3)

NPJ Digit Med · 2024 · 研究 · 临床AD

**ChatGPT · 提名后跨队列复核**　研究反复请 ChatGPT 提名候选，再在范德堡大学医学中心和 All of Us 的老年人数据中检验排名前十的药物。合并分析中三种用药与较低的新发 AD 风险相关。

**解读边界**　两个队列都是观察性资料。用药适应证与医疗可及性可能影响比较，模型也可能重复训练语料中的既有假说。

### [Integrating Comorbidity Knowledge for Alzheimer's Disease Drug Repurposing using Multi-task Graph Neural Network](https://pubmed.ncbi.nlm.nih.gov/37350918/)

AMIA Jt Summits Transl Sci Proc · 2023 · 研究 · 基础研究

**多任务图神经网络 · 血管共病**　研究把 AD 与血管共病的遗传标记、分子互作和已知治疗纳入同一张图，再根据节点相似性提出重定位候选，并查阅相关文献。

**解读边界**　图中邻近可能来自共同风险因素。改善共病、缓解伴随症状和改变 AD 病理需要分别检验。

### [Artificial intelligence assisted identification of potential tau aggregation inhibitors: ligand- and structure-based virtual screening, in silico ADME, and molecular dynamics study](https://doi.org/10.1007/s11030-023-10645-3)

Mol Divers · 2023 · 研究 · 基础研究

**PyRMD · tau 聚集虚拟筛查**　机器学习筛查结合结构模拟，最终提名七个可能干预 tau 聚集的候选。研究产出是按计算证据筛选的待测清单。

**解读边界**　预测结合不能证明实际抑制聚集。不同 tau 构象、神经元毒性与脑内暴露均可能改变候选顺序。

### [Synthesize heterogeneous biological knowledge via representation learning for Alzheimer's disease drug repurposing](https://doi.org/10.1016/j.isci.2022.105678)

iScience · 2022 · 研究 · 基础研究

**多任务深度学习 · 神经元验证**　研究把分子互作、转录变化、临床前与人群证据用于候选排序。作者在神经元细胞中观察到若干组合降低氧化应激，同时维持细胞活力和形态。

**解读边界**　细胞活力与氧化应激只覆盖部分效应。组合能否带来超出单药的长期认知获益仍待检验。

### [Experimental and real-world evidence supporting the computational repurposing of bumetanide for APOE4-related Alzheimer's disease](https://doi.org/10.1038/s43587-021-00122-7)

Nat Aging · 2021 · 研究 · AD病理

**APOE 分层 · 转录组逆转与模型验证**　按 APOE 基因型匹配脑组织与药物扰动表达谱后，布美他尼成为候选。研究报告小鼠和人源神经元中的相关变化，另在两套老年人病历中观察到用药者的 AD 患病率较低。

**解读边界**　模型按 APOE 分层，病历中的患病率关联不能证明预防作用。后续 Medicare 纵向研究未见显著关联，两项研究的终点和人群不同。

[正式更正](https://doi.org/10.1038/s43587-021-00144-1)　更正仅补充致谢中漏列的一项 NIH 资助，未涉及分析或研究结论。

### [Machine learning identifies candidates for drug repurposing in Alzheimer's disease](https://doi.org/10.1038/s41467-021-21330-0)

Nat Commun · 2021 · 研究 · AD病理

**DRIAD · 药物扰动与 Braak 分期**　研究以 80 种药物在人源神经细胞培养物中引起的表达变化为特征，按这些基因集合预测脑组织 Braak 病理分期的能力排列候选。

**解读边界**　分期预测力说明药物作用涉及与病理相关的基因。作用方向及能否逆转病理需要单独检验。

### [Lecanemab in Early Alzheimer's Disease](https://pubmed.ncbi.nlm.nih.gov/36449413/)

NEJM · 2023 · 研究 · 临床AD

**Clarity AD · Lecanemab 抗 Aβ 抗体 III 期随机试验**　1,795 名有淀粉样病理证据的早期 AD 参与者接受随机分组。18 个月时，仑卡奈单抗组 CDR-SB 平均增加 1.2100 分，安慰剂组增加 1.6600 分，两组均有恶化。

**解读边界**　平均恶化少 0.45 分不代表每个人都有可感知的改善。治疗组出现输注反应和淀粉样蛋白相关影像异常（ARIA），需将风险与疗效分别建模。

### [Donanemab in Early Symptomatic Alzheimer Disease: The TRAILBLAZER-ALZ 2 Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/37459141/)

JAMA · 2023 · 研究 · 临床AD

**TRAILBLAZER-ALZ 2 · Donanemab 抗 Aβ 抗体 III 期随机试验**　研究纳入 1,736 名有淀粉样及 tau 病理证据的早期有症状 AD 参与者。第 76 周，多奈单抗组综合认知和功能量表 iADRS 的平均下降幅度在合并人群中较安慰剂少 2.9200 分。

**解读边界**　低至中等 tau 组和合并人群是不同分析集。试验存在脑水肿和严重不良事件，不能仅据斑块变化预测净获益，也不能跨试验直接比较抗体优劣。

### [Trial of Solanezumab in Preclinical Alzheimer's Disease](https://pubmed.ncbi.nlm.nih.gov/37458272/)

NEJM · 2023 · 研究 · AD病理

**A4 · 临床前 AD III 期随机试验**　1,169 名认知未受损但脑内淀粉样蛋白升高的参与者随机分组。240 周内，solanezumab 组的淀粉样蛋白累积较少，主要认知终点 PACC 未显示显著获益。

**解读边界**　靶向单体 Aβ 的这一试验不能回答其他抗体或疾病阶段的疗效问题。病理阳性、临床症状和预防效果应分开标注。

### [Modified titration of donanemab reduces ARIA risk and maintains amyloid reduction](https://pubmed.ncbi.nlm.nih.gov/40172303/)

Alzheimer’s & Dementia · 2025 · 研究 · 临床AD

**TRAILBLAZER-ALZ 6 · 随机比较抗体给药方案**　843 人被随机分至四组。第 24 周，多奈单抗改良递增组的水肿或积液型影像异常（ARIA-E）发生率为 13.70%，标准组为 23.70%。两组平均淀粉样蛋白降幅相近。

**解读边界**　主要终点是 ARIA-E 风险。相近的斑块变化不能证明长期认知获益等效。达到试验停药标准的数据应采用期刊更正值。

[正式更正](https://doi.org/10.1002/alz.70576)　更正第 3.6 节及附表 S12、S13 中达到停药标准的人数及比例。第 24 周改良组更正为 66 人（32.80%），未更改主要终点 ARIA-E 发生率。

### [Amyloid-Related Imaging Abnormalities With Donanemab in Early Symptomatic Alzheimer Disease: Secondary Analysis of the TRAILBLAZER-ALZ and ALZ 2 Randomized Clinical Trials](https://pubmed.ncbi.nlm.nih.gov/40063015/)

JAMA Neurology · 2025 · 研究 · 临床AD

**多奈单抗安全性 · 试验二次分析**　分析合并两项安慰剂对照试验及开放标签补充研究，共 3,030 人。APOE ε4 拷贝数较多、基线脑微出血较多、皮质表面铁沉积和较高平均动脉压均与更高 ARIA-E 风险相关。

**解读边界**　风险因素没有随机分配，部分分析为事后探索。预测时须将治疗前影像与治疗中发现的异常分开，并对外部病例重新验证。

### [Predictors of amyloid-related imaging abnormalities in a real-world cohort treated with anti-amyloid therapy](https://pubmed.ncbi.nlm.nih.gov/43129880/)

Journal of Alzheimer’s Disease · 2026 · 研究 · 临床AD

**常规诊疗中的 ARIA · 回顾性风险建模**　研究回顾接受仑卡奈单抗或多奈单抗的 153 名患者，其中 32 人发生 ARIA。携带更多 APOE ε4 等位基因与更高的 ARIA 发生率相关。

**解读边界**　事件数量有限，纯合子风险估计区间很宽。研究合计水肿、出血和混合型异常，不能把事件率直接当作 ARIA-E 风险。

### [The TREM2 agonistic antibody AL002 in early Alzheimer's disease: a phase 2 randomized trial](https://pubmed.ncbi.nlm.nih.gov/41787076/)

Nature Medicine · 2026 · 研究 · 临床AD

**AL002 · 小胶质细胞 TREM2 激动抗体 II 期随机试验**　381 名早期 AD 参与者接受随机分组。AL002 使脑脊液可溶性 TREM2 下降、骨桥蛋白升高，但各剂量组与安慰剂组在主要终点 CDR-SB 变化上均无显著差异。

**解读边界**　中枢靶点响应与患者获益可能分离。研究还观察到类似 ARIA 的影像改变，阴性结果应限定在所测药物、阶段和终点内。

### [Tau-targeting antisense oligonucleotide MAPTRx in mild Alzheimer's disease: a phase 1b, randomized, placebo-controlled trial](https://pubmed.ncbi.nlm.nih.gov/37095250/)

Nature Medicine · 2023 · 研究 · 临床AD

**MAPTRx / BIIB080 · tau 反义寡核苷酸 Ib 期随机试验**　46 名轻度 AD 参与者入组。研究以安全性为主要终点，探索性分析发现脑脊液总 tau 随剂量增加而下降，较高剂量的两个组观察到平均降幅超过一半。

**解读边界**　这项早期研究可以评估分子靶点响应，样本量与终点设置均不足以判断认知下降是否减缓。后续 PET 分析来自同一试验。

[正式更正](https://doi.org/10.1038/s41591-023-02639-3)　更正作者 Daniel Blackburn 的机构署名，未变更试验结果。

### [Exploratory Tau Biomarker Results From a Multiple Ascending-Dose Study of BIIB080 in Alzheimer Disease: A Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/37902726/)

JAMA Neurology · 2023 · 研究 · AD病理

**BIIB080 · tau PET 亚研究与开放延长期**　在 MAPTRx 同一项 Ib 期试验中，25 周 PET 亚研究有 13 人。第 100 周的 12 人影像随访显示，所评估各脑区的 tau PET 信号相较基线降低。

**解读边界**　长期观察缺少同步安慰剂对照。合并证据时应按 NCT03186989 去重，不能把两篇论文当作两项独立随机试验。

### [Clinical Efficacy, Safety and Imaging Effects of Oral Valiltramiprosate in APOEε4/ε4 Homozygotes with Early Alzheimer's Disease: Results of the Phase III, Randomized, Double-Blind, Placebo-Controlled, 78-Week APOLLOE4 Trial](https://pubmed.ncbi.nlm.nih.gov/41015981/)

Drugs · 2025 · 研究 · 临床AD

**APOLLOE4 · 口服 Aβ 寡聚体抑制剂 III 期试验**　研究纳入 325 名 APOE ε4 纯合的早期 AD 参与者。78 周时，valiltramiprosate 在总体疗效分析中未显著改善主要认知终点 ADAS-Cog13，影像分析显示海马萎缩较慢。

**解读边界**　预设轻度认知障碍亚组的部分临床结果仅达到名义显著性，尚需独立验证，也不能外推至其他基因型。

### [Clinical, imaging and blood biomarker outcomes in a Phase 3 clinical trial of tau aggregation inhibitor hydromethylthionine mesylate in mild cognitive impairment and mild to moderate dementia due to Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/41570392/)

Journal of Prevention of Alzheimer’s Disease · 2026 · 研究 · 临床AD

**HMTM · 口服 tau 聚集抑制剂 III 期试验**　598 名 Aβ-PET 阳性参与者入组。52 周时，HMTM 与对照组在认知和日常生活能力两个共同主要终点上均未显著分离。随后所有组均接受 HMTM。

**解读边界**　作者认为对照物可能存在症状效应。延迟起始阶段的轻度认知障碍亚组信号及影像变化，不能代替原随机对照阶段的主要终点。

### [Ultrasound Blood-Brain Barrier Opening and Aducanumab in Alzheimer's Disease](https://pubmed.ncbi.nlm.nih.gov/38169490/)

NEJM · 2024 · 研究 · AD病理

**聚焦超声与抗体递送 · 血脑屏障开放研究**　在 3 名接受 aducanumab 的参与者中，研究比较同一人双侧对应脑区。暂时开放血脑屏障的一侧在 PET 上呈现数值更大的 Aβ 负荷降幅。

**解读边界**　同一个体的脑区对照适合提出局部递送假设。只有 3 位独立参与者，不能把脑区数当作样本量，也不能据此判断长期认知结局或安全性。

### [Safety, tolerability, and efficacy estimate of evoked gamma oscillation in mild to moderate Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/38515445/)

Frontiers in Neurology · 2024 · 研究 · 临床AD

**OVERTURE · γ 节律声光刺激随机假刺激对照试验**　76 名轻中度 AD 参与者入组。半年随访主要评估安全性与耐受性，MADCOMS、CDR-SB 和 ADAS-Cog14 的组间差异均未达显著，部分次要指标出现信号。

**解读边界**　试验缺乏充分检验临床疗效的统计功效。不能据名义显著的次要终点认定疗效，也不能据阴性结果排除可能效应。

### [Effects of 52 weeks of precuneus rTMS in Alzheimer's disease patients: a randomized trial](https://pubmed.ncbi.nlm.nih.gov/40176122/)

Alzheimer’s Research & Therapy · 2025 · 研究 · 临床AD

**楔前叶重复经颅磁刺激 · 随机假刺激对照试验**　48 名轻中度 AD 患者随机分组。52 周时，刺激组的 CDR-SB 估计恶化幅度小于假刺激组。基线默认模式网络连接较强与较好的治疗反应相关。

**解读边界**　只有 32 人完成研究，31 名入组者来自既往 24 周研究的延长随访。网络特征对疗效差异的预测价值仍需在独立多中心人群中检验。

### [Home-based transcranial photobiomodulation improves cognitive function in mild cognitive impairment due to Alzheimer's disease: A randomized, double-blind, placebo-controlled confirmatory trial](https://pubmed.ncbi.nlm.nih.gov/42024020/)

Journal of Alzheimer’s Disease · 2026 · 研究 · MCI

**经颅光生物调节 · 随机双盲安慰对照试验**　研究纳入 80 名按临床标准判定为 AD 所致轻度认知障碍的参与者。第 13 周，干预组韩文版蒙特利尔认知评估量表（MoCA-K）得分变化优于安慰对照组。

**解读边界**　短期认知测验不能确定痴呆转化率是否降低。研究也未证明长期功能获益或假设的细胞代谢机制。

### [Structured vs Self-Guided Multidomain Lifestyle Interventions for Global Cognitive Function: The US POINTER Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/40720610/)

JAMA · 2025 · 研究 · 认知下降

**US POINTER · 多领域生活方式随机对照试验**　2,111 名认知下降风险较高的老年人接受两年结构化或自我指导的生活方式干预。两组的综合认知得分均上升，结构化组每年的平均增幅比自我指导组多 0.0290 个标准差。

**解读边界**　两组都接受干预。主要结局为认知量表变化，未直接检验 AD 发病率，也未证明由 AI 个性化分配干预能够增益。

### [Alzheimer's disease drug development pipeline: 2026](https://pubmed.ncbi.nlm.nih.gov/42095064/)

Alzheimers Dement (N Y) · 2026 · 综述 · AD 相关

**2026 年药物管线年报**　作者以 2026 年 1 月 1 日为观察点，按在研药物口径识别 158 种药物、192 项试验，包括影响疾病过程以及针对症状的研究。

**解读边界**　该截面不含全年新增。不能拿全部历史登记、不同分期次数或本网站的非药物研究与其直接比较。

### [Evaluation of amyloid change as a surrogate for cognitive decline: demonstration in individual-level data from the A4 study of solanezumab](https://pubmed.ncbi.nlm.nih.gov/41700142/)

Alzheimers Dement (N Y) · 2026 · 研究 · AD 相关

**A4 个体数据与替代终点**　在 A4 研究 812 名参与者的资料中应用工具变量和中介分析。由于病程变化及药物对淀粉样负荷的影响有限，估计精度不足。

**解读边界**　不能确认淀粉样蛋白变化可以替代临床终点。与 A4 主报告来自同一试验，需跨多个独立试验检验。

### [Two Phase 3 Trials of Gantenerumab in Early Alzheimer's Disease](https://pubmed.ncbi.nlm.nih.gov/37966285/)

N Engl J Med · 2023 · 研究 · AD 相关

**GRADUATE I 与 II · 随机试验**　早期 AD 的两项 III 期试验中，gantenerumab 组在第 116 周的淀粉样斑块负荷较低，临床量表未显示显著减缓衰退。

**解读边界**　一个药物的试验结果不能直接推及全部抗体。影像靶向变化和临床获益需要不同的检验。

### [Valacyclovir Treatment of Early Symptomatic Alzheimer Disease: The VALAD Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/41405855/)

JAMA · 2026 · 研究 · AD 相关

**VALAD · 抗病毒治疗随机试验**　120 名 HSV 血清抗体阳性的早期有症状 AD 参与者随机分组。78 周时伐昔洛韦组的主要认知结局比安慰剂组恶化更多。

**解读边界**　这是 HSV 阳性患者的治疗试验。它与带状疱疹疫苗的预防研究涉及不同病毒、干预、人群与结局，不能彼此替代。

### [A digital twin methodology using retrospective patient data for sample size reduction in Alzheimer's disease clinical trials](https://pubmed.ncbi.nlm.nih.gov/42046101/)

Alzheimers Res Ther · 2026 · 研究 · AD 相关

**试验数字孪生与预测辅助推断**　基于符合特定试验入组条件的 ADNI 参与者模拟 18 个月试验。在假设治疗使衰退减缓 25.00%、把握度为 90.00% 时，估算所需样本量减少 9.50% 至 19.00%。

**解读边界**　数字来自模型模拟。真实试验在失访、诊疗变化及跨中心误差下能否节省同等样本仍待验证。

### [Digital memory assessments and plasma pTau217 enable efficient preclinical Alzheimer's trials](https://pubmed.ncbi.nlm.nih.gov/41653883/)

J Prev Alzheimers Dis · 2026 · 研究 · AD 相关

**数字记忆测评与血浆 pTau217 双重富集**　在认知正常、淀粉样蛋白阳性的老年人中，两类信息联合可选出进展较快的人群。论文中的预防试验样本量估计由每组 3,252 人降至 818 人。

**解读边界**　这是富集后样本量的统计估算。最快进展者未必对治疗最敏感，还应核算筛查失败和代表性损失。

### [Endophenotype-based in silico network medicine discovery combined with insurance record data mining identifies sildenafil as a candidate drug for Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/35572351/)

Nature Aging · 2021 · 研究 · 临床AD

**网络医学与保险理赔回顾**　疾病网络将西地那非列为候选，研究在覆盖 723 万人的保险数据中观察到用药与较低 AD 诊断风险相关。

**解读边界**　用药适应证和患者构成会影响比较。观察关联无法证明预防作用。作者后来更正了对照设计的表述。

[正式更正](https://doi.org/10.1038/s43587-023-00396-z)　作者更正了观察性研究设计的描述，删除了声称采用新使用者主动对照设计的措辞。

### [No association between initiation of phosphodiesterase-5 inhibitors and risk of incident Alzheimer's disease and related dementia: results from the Drug Repurposing for Effective Alzheimer's Medicines study](https://pubmed.ncbi.nlm.nih.gov/36330433/)

Brain Communications · 2022 · 研究 · 混合终点

**主动对照与倾向评分匹配**　DREAM 研究在肺高血压患者中比较两类新开始使用的药物，四种分析均未发现 PDE5 抑制剂降低 AD 及相关痴呆风险的明确证据。

**解读边界**　人群、药物类别和复合终点与既有西地那非研究不同，解读差异要先对齐研究问题。

### [High-throughput target trial emulation for Alzheimer's disease drug repurposing with real-world data](https://pubmed.ncbi.nlm.nih.gov/38081829/)

Nature Communications · 2023 · 研究 · 临床AD

**高通量目标试验模拟**　两个大型医疗数据库用于模拟数千种药物的目标试验。在平衡基线协变量方面，深度倾向评分模型并非总能胜过逻辑回归。

**解读边界**　已测变量平衡仍无法消除未测混杂。大规模筛选还需多重比较控制和独立复现。

### [Associations of semaglutide with first-time diagnosis of Alzheimer's disease in patients with type 2 diabetes: Target trial emulation using nationwide real-world data in the US](https://pubmed.ncbi.nlm.nih.gov/39445596/)

Alzheimer’s & Dementia · 2024 · 研究 · 临床AD

**电子病历目标试验模拟**　研究在 1,094,761 名既往无 AD 诊断的 2 型糖尿病患者中模拟七项目标试验，观察到司美格鲁肽与三年内较少的首次 AD 诊断相关。

**解读边界**　研究关注首次诊断记录，未检验已有症状者的病程是否减慢。残余混杂和就诊频率可能影响结果。

### [Efficacy and safety of oral semaglutide 14 mg (flexible dose) in early-stage symptomatic Alzheimer's disease (evoke and evoke+): two phase 3, randomised, placebo-controlled trials](https://pubmed.ncbi.nlm.nih.gov/41865758/)

The Lancet · 2026 · 研究 · 临床AD

**临床参照 · 随机对照试验**　evoke 与 evoke+ 两项 III 期试验共随机分配 3,808 名早期有症状的 AD 患者。104 周 CDR-SB 变化未显示口服司美格鲁肽相较安慰剂能减缓进展。

**解读边界**　该试验检验已患病人群的治疗效果，不能直接回答糖尿病患者首次 AD 诊断的预防问题。

### [Deep contrastive learning framework identifies cell-type-specific drug targets in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/42382038/)

Alzheimer’s & Dementia: DADM · 2026 · 研究 · 基础研究

**细胞类型特异性对比学习**　alzCL 整合脑组织单核转录组与蛋白互作图，对不同细胞类型的 AD 相关基因分别排序，再结合药物靶点关系提出候选。

**解读边界**　基因关联预测与药物临床获益相距甚远。验证应排查训练网络和已知靶点标签的重叠。

### [RepurposeAD: Knowledge Graph-Guided LLM Reasoning for Alzheimer's Drug Repurposing](https://pubmed.ncbi.nlm.nih.gov/43093334/)

Pharmaceuticals · 2026 · 研究 · 基础研究

**知识图谱与大语言模型**　RepurposeAD 将多跳路径检索、试验信息和文献证据结合，用大语言模型汇总依据并重排候选，在 1,847 条药物与疾病关联上评测。

**解读边界**　已知关联的排名不能估计新试验成功率。需按时间截断图谱与文献并检查预训练知识泄漏。

### [Prediction of Cognitive Decline for Enrichment of Alzheimer's Disease Clinical Trials](https://pubmed.ncbi.nlm.nih.gov/35841241/)

Journal of Prevention of Alzheimer’s Disease · 2022 · 研究 · 混合终点

**认知下降预测与试验富集**　研究使用 ADNI、NACC、OASIS-3 等来源共 2,098 名参与者的数据，按基线信息预测 24 或 48 个月内 CDR-SB 变化，并估计筛选高风险者对试验样本量的影响。

**解读边界**　更可能进展不代表治疗获益更大。只纳入高风险者可能降低试验结果的适用范围。

### [Using AI-generated digital twins to boost clinical trial efficiency in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/41281734/)

Alzheimer’s & Dementia: TRCI · 2025 · 研究 · 混合终点

**数字孪生与预后协变量调整**　模型基于 6,736 人的历史数据预测安慰剂下的临床变化，在 AWARE 试验中将预测作为协变量，部分认知结局的残差方差有所降低。

**解读边界**　方差降低不支持直接取消随机对照组。迁移到新试验前须锁定训练数据和分析方案。

### [AI-guided patient stratification improves outcomes and efficiency in the AMARANTH Alzheimer's Disease clinical trial](https://pubmed.ncbi.nlm.nih.gov/40675957/)

Nature Communications · 2025 · 研究 · 临床AD

**预后模型与事后分层**　AMARANTH 试验总体未观察到认知获益。研究者用基线预后模型重新分层，在较早期且预计进展慢的亚组中观察到治疗相关信号。

**解读边界**　事后亚组容易受多重比较影响。应在独立试验中预先指定分层规则和治疗交互检验。

### [Integrated Multi-Omics Reveals a Shared Calcium-Immune Dysregulation Axis Linking Atrial Fibrillation and Alzheimer's Disease](https://doi.org/10.1002/cns.71320)

CNS Neurosci Ther · 2026 · 研究 · 基础研究

**房颤与 AD · 跨病种特征筛选**　研究分别分析房颤和 AD 的转录组，结合机器学习筛出 5 个核心基因，并在两种动物模型中检查蛋白变化。研究提供了可供跨病种验证的候选信号。

**解读边界**　分开比较两种疾病与各自对照，不能回答房颤患者中谁会发生 AD。模型特征、动物结果或计算对接均不足以证明人体干预有效。线上日期按出版方登记的 12 月 26 日，Europe PMC 卷期首日为 12 月 1 日。

### [A phase III trial of ALZT-OP1 (cromolyn + ibuprofen) in early Alzheimer's disease: Primary results and exploratory analyses by APOE4 genotype](https://doi.org/10.1177/13872877261498247)

J Alzheimers Dis · 2026 · 研究 · 临床AD

**Cognite · 联合治疗的比较对象**　这项四臂随机试验的论文报告 619 人，修正意向治疗分析纳入 594 人。第 72 周 CDR-SB 变化中，联合组与两种单药组的主要比较均未达显著。APOE4 非携带者中与安慰剂的探索性差异也未达显著（P = 0.0690）。

**解读边界**　登记 NCT02547818 记载入组 620 人，主要结局描述还提到安慰剂。论文摘要将安慰剂对照列为次要或探索性比较。需查揭盲前方案、统计分析计划及人群流程，不能仅凭差异判断更换终点或把亚组信号解读为协同作用。

### [Integrating genetically predicted transcriptomic signatures with longitudinal real-world data for drug repurposing in Alzheimer's disease](https://doi.org/10.1186/s13195-026-02215-0)

Alzheimers Res Ther · 2026 · 研究 · 观察研究

**转录组筛选与多队列复核 · 阿司匹林**　研究从转录组特征提名阿司匹林，在 Vanderbilt、All of Us 与保险理赔资料中，65 岁前开始使用与较低的新发 AD 风险相关。研究还报告了类器官中的通路变化。

**解读边界**　用药适应证及健康行为可能造成混杂。这里没有随机分配，类器官也不测认知获益。与 ASPREE 比较时应先对齐起始年龄和结局。采用期刊版，早期同题研究 PMID 42183357 不另计独立复现。

### [Randomized placebo-controlled trial of the effects of aspirin on dementia and cognitive decline](https://doi.org/10.1212/WNL.0000000000009277)

Neurology · 2020 · 研究 · 预防研究

**ASPREE · 老年人随机安慰剂对照**　19,114 人中位随访 4.7000 年。阿司匹林组和安慰剂组的临床很可能 AD 风险未见显著差异，风险比为 0.9600（95.00% CI 0.7400 至 1.2400），认知变化也相近。

**解读边界**　受试者主要为 70 岁以上社区老人，美国部分少数族裔从 65 岁起纳入。该研究没有检验 65 岁前起始用药的假设。未见显著差异也不等于证明等效。

## 治疗安全

### [Artificial Intelligence Assistive Software Tool for Automated Detection and Quantification of Amyloid-Related Imaging Abnormalities](https://pubmed.ncbi.nlm.nih.gov/38345816/)

JAMA Netw Open · 2024 · 研究 · AD 相关

**AI 辅助影像阅片**　16 名放射科医师交叉阅读 199 组来自 aducanumab 试验的基线与随访 MRI。AI 辅助下，水肿型和出血型淀粉样蛋白相关影像异常（ARIA）的检测表现均有提升。

**解读边界**　回顾性读片研究测量检出表现。不能据此断言临床严重事件下降，需按治疗药物、扫描协议和医院另做验证。

[正式更正](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2856236)　期刊说明生产过程中误删了利益冲突披露，后补回相关任职、持股等信息，并在方法中明确工具厂商为 icometrix。通知未报告读片结果变动。

### [Eligibility for Anti-Amyloid Therapies in Patients With Biomarker-Confirmed Atypical Alzheimer Disease Phenotypes](https://pubmed.ncbi.nlm.nih.gov/42555876/)

Neurology · 2026 · 研究 · AD 相关

**非典型 AD 的入组外推**　对 184 名经标志物确认的非典型 AD 患者回顾性套用试验和使用标准，多数不符合资格。简易精神状态检查评分是重要排除因素。

**解读边界**　单中心的理论入选性推演。排除标准对不同表型影响可能不同，既不能推断被排除者不会受益，也不支持自动放宽标准。

## 症状与生活

### [Brexpiprazole for the Treatment of Agitation in Alzheimer Dementia: A Randomized Clinical Trial](https://pubmed.ncbi.nlm.nih.gov/37930669/)

JAMA Neurol · 2023 · 研究 · AD 相关

**激越症状的安慰剂对照试验**　阿尔茨海默病痴呆伴激越的人群中，研究报告 brexpiprazole 组 12 周时激越量表评分改善多于安慰剂组。

**解读边界**　主要结局是激越症状，不能解读为记忆改善或延缓神经退行。短期组间差异不能替代完整长期安全评估。

## 预防与风险

### [Herpes zoster vaccination and incident dementia in Canada: an analysis of natural experiments](https://pubmed.ncbi.nlm.nih.gov/41579903/)

Lancet Neurol · 2026 · 研究 · 全因痴呆

**加拿大自然实验**　加拿大团队利用出生日期对应的公共接种资格门槛，报告获得带状疱疹疫苗资格与较少新发痴呆诊断相关。

**解读边界**　需分别估计资格效应与实际接种效应。局部门槛、接种差异、诊断记录和跨省比较影响解释，另有方法学质疑。

### [Natural experiments of herpes zoster vaccination: Quantifying the implied vaccine effectiveness against dementia](https://pubmed.ncbi.nlm.nih.gov/42754179/)

Brain Behav Immun · 2026 · 研究 · 全因痴呆

**对接种资格自然实验的敏感性检验**　研究者将资格效应与实际接种差异结合，发现一些研究隐含的保护幅度难以解释，提出独立复核的必要性。

**解读边界**　属于对估计和可解释性的学术讨论，并无正式撤稿含义。群体趋势和局部门槛估计的目标不同。按 2026 年在线版标示，卷期标为 2027 年。

### [Suvorexant Acutely Decreases Tau Phosphorylation and Aβ in the Human CNS](https://pubmed.ncbi.nlm.nih.gov/36897120/)

Ann Neurol · 2023 · 研究 · 认知正常人群

**睡眠相关干预的急性标志物试验**　38 名认知正常参与者的随机试验中，研究者观察到 suvorexant 对脑脊液部分 Aβ 和 tau 磷酸化指标的短时间影响，不同位点并不一致。

**解读边界**　急性生物标志物反应不足以估计长期认知获益、预防效果或 AD 患者疗效。

### [Hearing intervention versus health education control to reduce cognitive decline in older adults with hearing loss in the USA (ACHIEVE): a multicentre, randomised controlled trial](https://pubmed.ncbi.nlm.nih.gov/37478886/)

Lancet · 2023 · 研究 · 老年认知变化

**ACHIEVE · 听力与认知随机试验**　听力干预与健康教育对比，合并队列的三年总体认知变化未见显著组间差异。预设敏感性分析提示两个招募来源的效应有差异。

**解读边界**　总样本与不同风险人群的结果应分开。听力改善也可能影响测量过程，无法据此推断 AD 发病率下降。

## 新疗法探索

### [Senolytic therapy in mild Alzheimer's disease: a phase 1 feasibility trial](https://pubmed.ncbi.nlm.nih.gov/37679434/)

Nat Med · 2023 · 研究 · AD 相关

**细胞衰老相关干预 · I 期可行性**　5 名早期有症状的 AD 参与者完成 12 周开放标签研究。研究者在其中 4 人的脑脊液检测到一种研究用药，认知及影像次要结局相对基线未见显著变化。

**解读边界**　极小样本且无平行对照。可检测到药物不等于已改变相关病理或临床进程。

### [Allogeneic mesenchymal stem cell therapy with laromestrocel in mild Alzheimer's disease: a randomized controlled phase 2a trial](https://pubmed.ncbi.nlm.nih.gov/40065171/)

Nat Med · 2025 · 研究 · AD 相关

**异体间充质细胞治疗 · IIa 期**　轻度 AD 的随机、双盲、安慰剂对照研究考察 laromestrocel。作者报告早期安全性结果及部分脑体积等探索指标的有利信号。

**解读边界**　小样本、多组比较，合并干预组的影像结果不能直接解释为确定的长期认知或生活功能获益。

### [ADAMANT: a placebo-controlled randomized phase 2 study of AADvac1, an active immunotherapy against pathological tau in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/37117834/)

Nat Aging · 2021 · 研究 · AD 相关

**ADAMANT · tau 主动免疫**　为期 24 个月的 II 期随机试验报告 AADvac1 引起抗体反应。安全性和耐受性为主要目标，全样本的认知和功能测验未见显著治疗效应。

**解读边界**　免疫反应本身并不回答临床疗效问题。探索性亚组结果需预先定义并独立验证。

### [Post hoc analysis of ADAMANT, a phase 2 clinical trial of active tau immunotherapy with AADvac1 in patients with Alzheimer's disease, positive for plasma p-tau217](https://pubmed.ncbi.nlm.nih.gov/39580468/)

Alzheimers Res Ther · 2024 · 研究 · AD 相关

**ADAMANT · 标志物亚组再分析**　对 ADAMANT 试验中血浆 p-tau217 升高的参与者做事后分析，报告部分神经退行和炎症相关标志物信号。

**解读边界**　与主论文共享试验人群。按事后筛选的亚组寻找信号不能改变原全样本的统计结果。

## 诊断智能体

### [AD-CARE: A Criteria-guided LLM Agent Framework for Alzheimer's Disease Dementia Assessment from Heterogeneous Routine Clinical Data](https://arxiv.org/abs/2603.25322v2)

arXiv · 2026 · 预印本 · 混合终点

**AD-CARE · 指南驱动的六项技能**　在五个队列的 59,019 个可评估病例中，先组织证据、再判断临床阶段，最后在痴呆病例中区分病因。还做了配对读者研究。

**解读边界**　v2 的四分类任务包含非 AD 痴呆。读者实验的准确性与用时不能替代真实转诊路径中的患者获益。

### [Evaluating Language-Model Agents for EEG-Based Dementia Diagnosis](https://doi.org/10.21203/rs.3.rs-11996317/v1)

Research Square · 2026 · 预印本 · 混合终点

**EEG · 同证据对照**　对 88 人的脑电研究把同一组分类器的输出交给数值融合与语言智能体。作者报告 14 组评估中未发现智能体带来准确性优势，两个智能体的暂缓判断比例却相差很大。

**解读边界**　小样本且有采集条件混杂。不能把未检出增益解释为所有临床任务上等效。

### [A large language model-based self-learning and critical agent framework for multimodal Alzheimer's disease diagnosis](https://doi.org/10.1037/neu0001079)

Neuropsychology · 2026 · 研究 · 混合终点

**多智能体 · 经验检索**　在 ADNI 用多个角色交叉复核临床维度，通过检索历史经验修改判断，无需额外训练即可整合不同特征。

**解读边界**　要对经验池做受试者级隔离，还应控制推理调用预算与重复采样。

### [Dementia-Agents: A Multi-Modal Multi-Agent System for Dementia Staging and Phenotyping](https://arxiv.org/abs/2606.21168v1)

arXiv · 2026 · 预印本 · 混合终点

**分域决策与概率汇总**　两个认知神经专科的 1,066 名患者用于测试多模态分期与表型预测。协调器对多个领域的判断做概率聚合。

**解读边界**　综合征分期和表型分类的标签不足以证明病理确诊能力。

### [ADAgent: LLM Agent for Alzheimer's Disease Analysis with Collaborative Coordinator](https://arxiv.org/abs/2506.11150v3)

arXiv · 2025 · 预印本 · 混合终点

**ADAgent · 工具路由**　将疾病分析工具、语言推理引擎和结果协调器组合，按输入模态及问题执行诊断或预后任务。

**解读边界**　工具可调用与选择最合适工具是两项能力。需加入工具故障、缺项和固定工具链作为对照。

### [Cerebra: A Multidisciplinary AI Board for Multimodal Dementia Characterization and Risk Assessment](https://arxiv.org/abs/2603.21597v2)

arXiv · 2026 · 预印本 · 全因痴呆

**Cerebra · 多专科协同**　在四个医疗系统的资料上整合结构化病历、文字与影像分析，面向风险预测、识别和交互查询。

**解读边界**　总体样本量不同于每项任务中同时有各模态的人数。痴呆风险结果不能直接归为 AD 病理识别。

## 科研智能体

### [An open agentic AI co-scientist for clinical and biomedical discovery](https://doi.org/10.1038/s41591-026-04808-6)

Nature Medicine · 2026 · 研究 · 基础研究

**OpenScientist · 数据分析与验证**　研究者提出问题，智能体检索、编程和执行分析。五项案例中包括评估 AD 血液标志物的表现，并由领域专家核查。

**解读边界**　跨学科案例各自的验证设计不同。某个隐匿队列上的生存分析结果不可移用到 AD 分类。

### [DeepQuest: From Knowledge Gaps to Scientific Discovery in Alzheimer's Disease](https://arxiv.org/abs/2611.26343v3)

arXiv · 2026 · 预印本 · 基础研究

**DeepQuest · 问题发现与证据审计**　从综述中提取未解问题，用数据可行性筛选、排序和实验审计连接假设与证据。作者报告部分关联在 ADNI 和 AIBL 获得支持。

**解读边界**　评审模型认可度、统计可重复性和新颖性要分别验证。需要事前封存的检索日期和独立留出队列。

### [Agentic EEG Pipeline Synthesis Using Large Language Models and the Model Context Protocol](https://doi.org/10.3390/s26206472)

Sensors (Basel) · 2026 · 研究 · 临床AD

**MCP · 脑电工作流**　LLM 通过工具协议组织脑电预处理，留下执行记录，并检验处理后特征能否区分 AD 和对照。

**解读边界**　一次流程可运行不足以证明不同随机种子、设备和操作者之间的结果一致。

### [The Findings Workflow: An agentic, collaborative, provenance-tracked framework for scientific data analysis with Claude Code](https://doi.org/10.64898/2026.10.28.762630)

bioRxiv · 2026 · 预印本 · 基础研究

**分析溯源与复现**　用 AD 血浆细胞外囊泡蛋白组数据复核既有结果，将发现与实际输入、代码、图表和方法绑定。

**解读边界**　复现原数据中的结论无法说明换一个队列后是否稳定。

### [Large Language Model-Based Agents for Automated Research Reproducibility: An Exploratory Study in Alzheimer's Disease](https://arxiv.org/abs/2505.23852v1)

arXiv · 2025 · 预印本 · 基础研究

**NACC · 自动复现**　挑选五项看起来可用 NACC Quick Access 复现的研究，让模拟团队生成并运行分析代码。部分失败来自实现错误或原方法缺项。

**解读边界**　选择容易复现的论文会影响成功率，原文描述不足与模型失误要分别计分。

### [Agentic AI for automated hypothesis testing in Alzheimer’s disease and related dementias](https://doi.org/10.64898/2025.12.02.25341517)

medRxiv · 2025 · 预印本 · 基础研究

**自动假设检验**　在 NACC 上检验 100 条文献假设，并用 100 条非 ADRD 假设做对照。系统区分了拒绝原假设、未见证据和无法检验三种结果。

**解读边界**　高拒绝原假设比例可能来自多重搜索，需要保留全部尝试并用独立数据确认。

### [The SEA-AD DREAM Challenge: Community benchmarking human and AI agent solutions for Alzheimer’s disease neuropathology prediction from single-nucleus transcriptomics](https://doi.org/10.64898/2026.07.02.736180)

bioRxiv · 2026 · 预印本 · AD病理

**SEA-AD DREAM · 模型到数据**　在单核转录组病理预测竞赛中引入智能体赛道，考察自主或有人指导的分析系统。

**解读边界**　同一捐献者可有多个脑区。跨脑区成绩和完全未见捐献者的成绩必须分报。

### [Metamorphic and Reference-Free Evaluation of a Hybrid LLM Causal Discovery Pipeline on Alzheimer's Cohorts](https://arxiv.org/abs/2612.14201v1)

arXiv · 2026 · 预印本 · 基础研究

**因果图 · 顺序交换检验**　在 ADNI 与 NACC 上交换变量的展示顺序，观察语言模型给出的因果方向。部分看似正确的边随展示顺序变化。

**解读边界**　交换测试能揭示不稳定，不能证明保持不变的边就是真实因果。

### [Multi agent large language models for biomedical hypothesis generation in drug combination discovery](https://doi.org/10.1016/j.isci.2025.113984)

iScience · 2025 · 研究 · 基础研究

**Coated-LLM · 联合用药假设**　用多智能体提出药物组合假设，并报告一个候选组合在体外聚集实验中的信号。

**解读边界**　体外结果无法证明人体有效或安全。排序性能应和独立实验的验证比例分开看。

### [NIBench: benchmarking autonomous AI agents for execution, skill evolution and scientific judgment in neuroimaging](https://arxiv.org/abs/2611.15831v1)

arXiv · 2026 · 预印本 · 基础研究

**NIBench · 科学判断**　用 56 个任务和 36 条论文主张区分流程执行、技能迁移与科学判断。智能体能复现数字，仍可能得出与专家不同的结论。

**解读边界**　少量论文中的判断任务对研究问题覆盖有限，且需设置无数据对照。

### [NeuroAgent: LLM Agents for Multimodal Neuroimaging Analysis and Research](https://arxiv.org/abs/2605.06584v1)

arXiv · 2026 · 预印本 · 临床AD

**NeuroAgent · 影像流程**　在 1,470 名 ADNI 参与者的数据上测试从意图解析到影像预处理。准确解析请求之后，实际步骤仍可能出错。

**解读边界**　执行成功率、质控合格率与下游诊断价值需要分层报告。

## 照护与交互

### [DemenCare: Caregiver-Centric Metrics and Pilot Evaluation for Informal Dementia Caregiver Support](https://arxiv.org/abs/2612.41344v1)

arXiv · 2026 · 预印本 · ADRD

**DemenCare · 人工评分**　以安全、可执行性、同理心、清晰度和证据支撑五个维度评估照护回答。两项人工评分试验中，检索增强未同步改善共情和转介。

**解读边界**　评的是回答表现，未验证长期照护负担或危机处理效果。

### [When Parents Have Dementia and Are Far Away-A Web-Based Chatbot for Overseas Adult Children: Randomized Waitlist-Controlled Trial and Acceptability Study](https://doi.org/10.2196/87336)

JMIR Aging · 2026 · 研究 · ADRD

**J-PDC30 · 等待名单随机试验**　56 名在华日本家庭成员随机分组，干预组使用日语聊天工具一个月。作者报告主观照护准备度改善。

**解读边界**　自愿招募、小样本、短随访。家属的自评准备度与被照护者的安全或生活质量需分开解释。

### [Governed AI-Agent Coordination for Dementia Care: Architecture, Safety Contracts, and Evidence-Derived Workflow Verification](https://arxiv.org/abs/2609.25956v2)

arXiv · 2026 · 预印本 · ADRD

**GCAC · 授权与长期记忆**　把观察、记忆、计划、工具许可和结果跟踪拆开，用 18 条场景轨迹验证同意变更、服务故障等流程。

**解读边界**　通过事先定义的流程测试无法证明实际减轻照护负担，也无法保证在未知场景中安全。

### [TALK-Dem: Benchmarking Embodied Task Planning under Dementia-Associated Communication Patterns](https://arxiv.org/abs/2609.38371v1)

arXiv · 2026 · 预印本 · ADRD

**TALK-Dem · 具身任务规划**　构建 4,800 条指令，模拟指代含混、话题漂移等五类沟通变化，比较六个开放权重模型与经验检索策略。

**解读边界**　受控的指令扰动不能覆盖真实家庭的表达多样性。计划成功率也不能替代物理安全评估。

### [AI-Care: A Conversational Agentic System for Task Coordination in Alzheimer's Disease Care](https://arxiv.org/abs/2605.08480v1)

arXiv · 2026 · 预印本 · ADRD

**AI-Care · 任务协调**　让使用者以语音或文字协调任务，并在遇到不明确的信息时澄清。四人初步试点评估了完成任务的可行性。

**解读边界**　样本很小，不足以估计长期使用体验或罕见错误率。

### [DemMA: Dementia Multi-Turn Dialogue Agent with Expert-Guided Reasoning and Action Simulation](https://arxiv.org/abs/2601.06373v1)

arXiv · 2026 · 预印本 · ADRD

**DemMA · 多轮患者模拟**　从专家建议构建多种记忆状态和对话角色，联合模拟语言与行为，用专家、医学生和模型评估。

**解读边界**　模拟角色可能放大刻板印象。训练用模拟对话的得分不可替代与真实当事人的评估。

### [MemoryLane: Supporting Reminiscence Conversations Between Older Adults with Mild Dementia and Lay Caregivers Using a Simulated AI Agent](https://arxiv.org/abs/2611.19013v1)

arXiv · 2026 · 预印本 · ADRD

**MemoryLane · 回忆对话**　照护者可调节模拟交谈伙伴的行为并审核生成图像。五名相关方的焦点小组提供了设计反馈。

**解读边界**　概念可接受性不能证明记忆改善。生成图片需要清晰标明来源并尊重当事人意愿。

### [Empowering Informal Caregivers of Persons With Early-Stage Dementia by Large Language Models: Mixed Methods Evaluation](https://doi.org/10.2196/79975)

JMIR Form Res · 2026 · 研究 · ADRD

**照护者混合方法评估**　围绕 32 个问题比较照护回答。实验系统的实用性和特异性改善，参与者报告更高满意度。

**解读边界**　满意度和对风险的理解可能分离，需另行观察行为结果。

### ["I don't see anything specifically about Black/African Americans." Testing an Alzheimer-specific generative AI tool tailored for African American/Black communities](https://doi.org/10.1145/3712295)

ACM Trans Comput Healthc · 2026 · 研究 · ADRD

**文化适配与可及性**　面向美国非裔及黑人社区测试 AD 生成式信息工具，研究凸显本地资源、语言难度与交互控制的重要性。

**解读边界**　本地经验不能概括为所有社区偏好，面向其他人群需重新共创。

### [Alzheimer Disease and Related Dementias Caregiver Burden on Reddit: Large Language Model-Assisted Measurement Study](https://doi.org/10.2196/103305)

JMIR Aging · 2026 · 研究 · ADRD

**照护负担测量**　利用 LLM 将网络社区发帖中的压力和具体照护情境转化为可核查的帖子级测量。

**解读边界**　发帖频率与身份并不代表患者或家庭的真实分布。不能用帖子占比估计人群患病率。

### [Towards Conversational Patient History-Taking: Voice-Interactive AI Agents for Pre-visit Dementia Diagnostic Interviews](https://aclanthology.org/2026.sigdial-1.5/)

SIGDIAL · 2026 · 研究 · ADRD

**语音 Agent · 诊前访谈**　在诊前访谈中收集叙述并组织病史，评估信息采集和用户体验。

**解读边界**　捕捉患者表述与判断症状是否客观存在是不同任务，需保留信息来源与知情者分歧。

## 纵向病历

### [CARE-AD: a multi-agent large language model framework for Alzheimer's disease prediction using longitudinal clinical notes](https://doi.org/10.1038/s41746-025-01940-4)

npj Digital Medicine · 2025 · 研究 · 临床AD

**CARE-AD · 多角色病历推理**　专科角色从历次病历抽取症状并汇总风险，回顾性研究将预测时间向首次记录 AD 诊断码之前回推，比较了单模型基线。

**解读边界**　首次编码日期取决于就诊频率和记录习惯，不能当作病理起点。请与 AD-CARE 四分类研究区分。

### [Dementia-R1: Reinforced Pretraining and Reasoning from Unstructured Clinical Notes for Real-World Dementia Prognosis](https://aclanthology.org/2026.emnlp-main.15/)

EMNLP · 2026 · 研究 · 混合终点

**Dementia-R1 · 强化学习**　围绕多次随访的非单调变化训练推理模型，在真实非结构化病历与 ADNI 做纵向预测，并在另一医院测试帕金森病痴呆预测。

**解读边界**　不同医院与不同病因同时改变。跨病种测试无法单独识别对 AD 的跨院迁移能力。

### [MERIT: Multi-agent EHR-grounded Risk Identification and Tailored Care for Early Cognitive Decline in Primary Care](https://doi.org/10.64898/2026.11.02.26367125)

medRxiv · 2026 · 预印本 · 认知下降

**MERIT · 动态病例摘要**　为初级保健持续更新认知和健康状态，生成病历摘要并评估信息完整性、准确性和可采纳性。

**解读边界**　真实工作流整合与对患者预后的改善仍需前瞻检验。

### [Evaluating Clinical Foundation Models for Early Alzheimer’s Disease and Related Dementia Prediction from Longitudinal EHRs](https://doi.org/10.64898/2026.09.01.26361933)

medRxiv · 2026 · 预印本 · ADRD

**临床基础模型与计数特征**　比较多种预测期和病历表示。透明的计数表示整体具有竞争力，跨院验证中两类方法泛化均受限。

**解读边界**　排除接近诊断的记录、按就诊密度匹配后，早期风险信号可能变化。

### [A retrieval-augmented generation large language model framework for accurate dementia identification from electronic health records](https://doi.org/10.64898/2026.01.24.26344477)

medRxiv · 2026 · 预印本 · 全因痴呆

**病历检索与病例识别**　在非结构化病历中检索痴呆证据，比较诊断码、关键词和 LLM。研究中额外加入结构化编码反而增加部分假阳性。

**解读边界**　识别已有记录中的病例与预测未来首次发病不同。

### [High-Throughput Phenotyping of the Symptoms of Alzheimer Disease and Related Dementias Using Large Language Models: Cross-Sectional Study](https://doi.org/10.2196/66926)

JMIR AI · 2025 · 研究 · ADRD

**临床症状抽取**　从病历自动抽取分散的认知与行为表型，再检验这些症状与脑区体积的关联。

**解读边界**　症状未被记录不能直接编码为不存在。脑区关联也不能单独定位个体病因。

## 知识与证据

### [Evidence-Temporal Retrieval-Augmented Generation for Biomedical Literature Analysis: Model Development and Evaluation in an Alzheimer's Disease Case Study](https://doi.org/10.2196/103794)

JMIR Bioinform Biotechnol · 2026 · 研究 · 基础研究

**ET-RAG · 证据等级与时效**　以 AD 文献问答为例，将研究设计和发表时间加入检索排序，并与相似度检索及全上下文比较，组合策略在试点中表现更好。

**解读边界**　更新排序不直接检验人群、终点改变时，模型是否有选择地修正旧结论。

### [DALK: Dynamic Co-Augmentation of LLMs and KG to answer Alzheimer's Disease Questions with Scientific Literature](https://aclanthology.org/2024.findings-emnlp.119/)

EMNLP Findings · 2024 · 研究 · 基础研究

**DALK · ADQA**　从科学文献构建知识图谱，再按问题由粗到细抽取图谱证据，在 ADQA 问答集测试。

**解读边界**　若构图文献和出题来源重合，答对题目不一定意味着能解析未见研究中的矛盾。

### [PharmkGPT A KG Enhanced RAG Framework for Reliable Biomedical Question Answering in Alzheimer's and Delirium](https://arxiv.org/abs/2612.05509v1)

arXiv · 2026 · 预印本 · 基础研究

**PharmkGPT · 图谱增强检索**　比较闭卷回答与检索增强回答，并单独报告能否找回原始出处。涉及 AD 与谵妄文献。

**解读边界**　检索命中原文不等于准确解释研究设计，也不能把文献支持当成个体治疗建议。

### [A new AI assisted approach aligns data standards and accelerates interoperability in biomedical research](https://doi.org/10.1038/s41746-026-02795-z)

npj Digital Medicine · 2026 · 研究 · 基础研究

**跨队列字段映射**　在 ADNI 和 GP2 上测试大模型对共同数据元素的映射。对于未见过的字段名，作者报告成功映射比例为 32.40%。

**解读边界**　字段同名时还可能存在单位、访视窗口和量表版本差异。错误映射比明确拒配更危险。

### [Geographic and demographic gaps in publicly available Alzheimer's disease datasets: A large language model-based discovery and analysis](https://doi.org/10.1177/20552076261470698)

Digit Health · 2026 · 研究 · 基础研究

**数据发现与偏差**　考察大模型能否找到公开介绍的 AD 数据资源，并分析人群覆盖。较新、规模小或区域性资源容易被漏检。

**解读边界**　检索结果的分布同时反映模型可见性与原始资源分布，不能等同于全球患者构成。

### [ADRD-Bench: An LLM Benchmark for Alzheimer’s Disease and Related Dementias](https://aclanthology.org/2026.findings-emnlp.1425/)

EMNLP Findings · 2026 · 研究 · ADRD

**ADRD-Bench · 知识与照护**　汇编 1,438 道既有医学题并加入 149 道照护题，对照模型在两个任务上的表现。

**解读边界**　固定选项测的是识别能力。面对信息不全的多轮求助是否能澄清、转交和纠错仍需单测。

## 影像基础模型

### [Assessing Cross-Cohort Generalization of Medical Foundation Models for MRI-based Alzheimer's Disease Classification](https://arxiv.org/abs/2612.28298v1)

arXiv · 2026 · 预印本 · 临床AD

**MRI · 队列可分性**　在六个队列的 3,095 次 T1 MRI 上比较六种视觉基础模型。特征越容易区分来源队列，外部 AD 分类表现往往越差。

**解读边界**　来源可分性是风险信号，相关性不能证明去除队列信息会保留所有疾病信息。

### [A vision-language foundation model for Alzheimer's disease diagnosis using MRI and clinical data](https://doi.org/10.1002/alz.71029)

Alzheimer’s & Dementia · 2025 · 研究 · 混合终点

**ADLIP · MRI 与病历对齐**　配对三维 T1 MRI 与临床资料，使用多教师训练，对三分类、零样本识别和认知分数估计进行比较。

**解读边界**　结构化病历转文本可能携带拟预测信息。必须核对编码、时间与标签之间的关系。

### [ADFound: A Foundation Model for Diagnosis and Prognosis of Alzheimer's Disease](https://doi.org/10.1109/jbhi.2025.3576436)

IEEE J Biomed Health Inform · 2025 · 研究 · 混合终点

**ADFound · 双重对比学习**　以多模态表示支持诊断和预后等多个下游任务，比较模态内与模态间学习。

**解读边界**　任务数量无法代替外部中心数。应逐项核查预训练和下游测试对象是否有交集。

### [Neuro-JEPA: Building and Evaluating Health-System Scale Neuroimaging Foundation Models with Mixture of Experts](https://doi.org/10.21203/rs.3.rs-11130462/v1)

Research Square · 2026 · 预印本 · 混合终点

**Neuro-JEPA · 多序列影像**　把不同 MRI 对比序列纳入联合嵌入预测与专家混合架构，测试淀粉样状态、MCI 转化等任务。

**解读边界**　多任务迁移结果受预训练数据、采集协议和下游目标影响，尚需独立复现。

### [Current gaps in downstream applications of fMRI foundation models: lessons learned from BrainLM & BrainHarmonix on Prevent-AD](https://doi.org/10.64898/2026.10.22.26366227)

medRxiv · 2026 · 预印本 · MCI

**PREVENT-AD · 独立迁移评估**　使用 343 名通过质控的受试者，比较 BrainLM、BrainHarmonix、功能连接和多数类基线。作者报告了代码迁移困难，多个临床任务的优势有限。

**解读边界**　只有部分样本有 PET。低事件率会放大不确定性，阴性结果仅针对所试的实现与数据。

### [MMAP: Multimodal Missing-Aware Pretraining for Longitudinal Alzheimer's Prediction](https://arxiv.org/abs/2609.26617v2)

arXiv · 2026 · 预印本 · 混合终点

**MMAP · 模态缺失预训练**　对齐影像与表格表示，并在输入不完整时生成缺失标记。评估临床阶段转换和淀粉样状态两类目标。

**解读边界**　真实缺检往往与转诊流程有关。随机遮掉已有检查不能模拟全部选择偏差。

## 序贯决策

### [A Verifiable Agentic Framework for Sequential Multimodal Prediction of Mild Cognitive Impairment Progression](https://doi.org/10.3390/bioengineering13111296)

Bioengineering (Basel) · 2026 · 研究 · MCI

**风险计算与语言解释分离**　在 ADNI 的 425 名 MCI 参与者中模拟 36 个月转化风险。风险由统计模型计算，动作由规则控制。两个模型在 40 张案例卡上均能复述风险，但各自选对 16 次和 15 次规则指定的动作。

**解读边界**　模拟额外检查的收益取决于哪些病例原本就有这些检查。规则符合度也不等同于临床最优动作。

### [Faithful Explanations under Missing Modalities in Multimodal Dementia Prognosis](https://arxiv.org/abs/2610.35430v1)

arXiv · 2026 · 预印本 · 混合终点

**缺失模态解释忠实性**　在多模态预测中遮蔽再恢复证据，检查语言解释是否引用了未见信息，是否把预测变化方向说反。结构化模板可消除部分错误。

**解读边界**　对模型行为的忠实解释不代表了解疾病机制。语言裁判还需对照人工样本。

### [SCOPE-AD: Sequential cost-aware ordinal-belief planning with energy-based models for diagnostic agents](https://arxiv.org/abs/2610.01278v1)

arXiv · 2026 · 预印本 · 混合终点

**SCOPE-AD · 非语言规划器**　用有序信念模型在临床分级与继续获取证据之间做选择，以检查成本和可用性约束动作。

**解读边界**　这是非 LLM 的关键对照。模拟预算与真实耗时、侵入性和支付成本需要分别标定。

## 语音与认知

### [Agentic Cognitive Profiling: Realigning Automated Alzheimer's Disease Detection with Clinical Construct Validity](https://arxiv.org/abs/2603.17392v1)

arXiv · 2026 · 预印本 · 混合终点

**ACP · 函数调用**　把认知评估拆成可审核的小任务，让语言模型提取行为证据，再由确定性函数计分，同时考察评分一致性和疾病预测。

**解读边界**　评分规则正确仍可能从转录中抽错事件。新增语言和量表需要独立效度验证与授权。

### [Predicting dementia from spontaneous speech using large language models](https://doi.org/10.1371/journal.pdig.0000168)

PLOS Digit Health · 2022 · 研究 · 临床AD

**GPT-3 · 转录嵌入**　通过自发言语的文本嵌入完成 AD 与对照分类及认知分数估计，比较传统声学特征。

**解读边界**　同一种看图说话任务上的病例对照区分能力，不保证自由会话也适用。

### [Early Detection of Alzheimer's Disease and Related Dementias From Spontaneous Speech Using Foundation Speech and Language Models: Comparative Evaluation](https://doi.org/10.2196/79411)

JMIR Form Res · 2026 · 研究 · 混合终点

**PREPARE · 基础模型对照**　在 PREPARE 挑战超过 1,600 名参与者的自发语音上比较多种开源语音和语言表示，声学表示保留了文本以外的信息。

**解读边界**　模型排序受转录系统及分组定义影响，不能直接迁移到其他语言或设备。

### [Multilingual Prediction of Cognitive Impairment with Large Language Models and Speech Analysis](https://doi.org/10.3390/brainsci14121292)

Brain Sci · 2024 · 研究 · MCI

**TAUKADIAL · 中英语音**　对 169 名中英文使用者采用 Whisper 嵌入与集成模型，区分 MCI 并预测认知量表得分。语言特异性建模影响结果。

**解读边界**　小样本双语评测不能证明其他方言或语言中保持相同性能。MCI 也不特指 AD。

### [Large Language Model Adaptation Strategies in Speech-Based Cognitive Screening: Systematic Evaluation](https://doi.org/10.2196/82608)

JMIR AI · 2026 · 研究 · 混合终点

**DementiaBank · 微调与提示**　系统比较示例选择、推理设计、分类头与词元级微调，部分适配后的开放权重模型可达到商业模型的表现。

**解读边界**　差异可能来自示例选择与适配预算，需在相同转录和说话人切分下复测。

### [Multimodal Dementia Prediction With Large Language Models: Cross-Attention Over Text, Audio, and Image](https://doi.org/10.2196/93279)

JMIR Aging · 2026 · 研究 · 混合终点

**三模态交叉注意力**　将描述图画的音频、文字和原刺激图共同编码，比较 AD 分类与认知量表分数回归。

**解读边界**　原图是共同刺激材料，不能把它理解成患者自身的医学影像。应更换图画验证迁移。

### [Cleaner Speech, Weaker Generalization: Revisiting Pitt-Derived Benchmarks for Alzheimer's Disease Detection](https://arxiv.org/abs/2609.00276v2)

arXiv · 2026 · 预印本 · 临床AD

**Pitt · 音频增强审计**　对比 Pitt 衍生版本，部分增强处理提升域内成绩，却降低跨域稳健性。语音大模型的输出分布也会改变。

**解读边界**　录音质量、人口匹配与样本选择可能同步变化，比较前需对齐说话人。

### [Do Multimodal Large Language Models Need Reasoning to Classify Dementia from Speech?](https://arxiv.org/abs/2607.00260v3)

arXiv · 2026 · 预印本 · 混合终点

**DeTAiL · 多模态推理**　在两个痴呆数据集上比较生成解释和读取模型内部表征，适配器在所测任务中优于依赖文字推理的方法。

**解读边界**　分类收益不能说明展示的解释可靠，需要独立的行为证据标注。

### [Multilingual classification across the Alzheimer's disease continuum comparing linguistic features with fine-tuned language models](https://arxiv.org/abs/2612.06063v1)

arXiv · 2026 · 预印本 · 混合终点

**跨语言 · 细调与手工特征**　在合并语种的评测中，微调多语模型表现优于所试手工特征。留出语言时结果随语言与语料变化。

**解读边界**　在混合语料上相近的两个分数不足以支持优劣判断，还需配对区间。

## 试验智能体

### [Empowering clinical trial design with agentic intelligence and real-world data](https://doi.org/10.1038/s41467-026-74501-2)

Nat Commun · 2026 · 研究 · 基础研究

**EmulatRx · 试验设计**　让 Agent 调用真实世界数据分析工具并生成试验设计报告。慢病案例包括纽约五个医疗系统中的 AD 和帕金森病。

**解读边界**　模拟入组规模与真实招募率之间仍隔着排除标准、代表性和参与意愿。

## 试验与文本

### [Clinical Trial Eligibility Criteria Decomposition and Parsing with Large Language Models](https://doi.org/10.3233/shti250928)

Stud Health Technol Inform · 2025 · 研究 · 基础研究

**试验入排条件分解**　将自由文本入排条件拆成结构化单元并评价抽取质量。修饰词和复杂限定关系仍难完整保留。

**解读边界**　字段一致性不保证日期、例外和否定作用域都正确，不能据此替代试验团队判定。

## 研究综述

### [Advancing the Alzheimer's disease research and care pipeline with agentic artificial intelligence: Opportunities, challenges, and priorities from the international clinical trials on Alzheimer's disease (CTAD) task force](https://doi.org/10.1016/j.tjpad.2026.100678)

J Prev Alzheimers Dis · 2026 · 观点 · ADRD

**CTAD 工作组 · Agent 议程**　工作组把研究发现、试验优化、诊断和照护导航串联起来，强调数据准备、临床协作和治理。

**解读边界**　专家议程为未来研究提供方向，没有给出特定系统的疗效证据。

### [A Scoping Review of Foundation Models in Dementia Research](https://doi.org/10.21203/rs.3.rs-11129492/v1)

Research Square · 2026 · 预印本 · 混合终点

**基础模型范围综述**　作者整理了 50 篇研究，指出预训练、微调与商业模型所用任务和指标差异大，且人群信息报告有限。

**解读边界**　取样和检索时间会影响结论，不宜跨任务计算总冠军。

## 数字基础模型

### [Leveraging a Foundation Model for the EEG-Based Diagnosis of Alzheimer's Disease](https://doi.org/10.1109/embc60369.2026.11837791)

IEEE EMBC · 2026 · 研究 · 临床AD

**LaBraM · 脑电表征**　将预训练脑电嵌入交给随机森林分类，同时检查预测风险与认知表现、频谱指标的相关性。

**解读边界**　生理指标相关性无法排除药物、睡眠或采集设备差异带来的混杂。

### [Benchmarking EEG Foundation Models for Decoding Alzheimer's Disease-Relevant Neural Dynamics](https://arxiv.org/abs/2611.36759v1)

arXiv · 2026 · 预印本 · 基础研究

**脑电迁移与遗传风险**　多种脑电基础模型可解码脑状态和工作记忆负荷，但在本研究的遗传风险预测上仅达到机会水平。

**解读边界**　任务间迁移存在边界，不能把编码认知负荷视为 AD 早筛已获验证。

### [Explainable foundation model for dementia screening and risk stratification using retinal fundus images](https://doi.org/10.1038/s41746-026-02968-w)

npj Digital Medicine · 2026 · 研究 · 全因痴呆

**眼底照相与风险分层**　在韩国健康检查数据上分析眼底基础模型风险分数与痴呆结局的关系，量化视盘附近等区域的显著性。

**解读边界**　特定健检人群的痴呆风险分层不等于直接观测 AD 病理。

### [A multimodal sleep foundation model for disease prediction](https://doi.org/10.1038/s41591-025-04133-4)

Nature Medicine · 2026 · 研究 · 全因痴呆

**SleepFM · 多导睡眠**　在约 65,000 人的多导睡眠记录上学习跨通道表示，研究未来多种疾病风险，痴呆是其中一项结局。

**解读边界**　多病种预测与 AD 特异性预测目标不同。接受睡眠检查者有明显选择机制。

## 病理基础模型

### [Integrating network medicine and foundation models reveals cell-type-specific regulatory alterations in Alzheimer's disease](https://doi.org/10.1093/nargab/lqag116)

NAR Genom Bioinform · 2026 · 研究 · 基础研究

**scGPT × 网络分析**　用单细胞基础模型给基因排序，再用网络方法分析细胞类型特异的调控模块。两类方法的信息并不完全重合。

**解读边界**　优先级和网络连接属于假设线索，不证明干预其靶点会改变人的病程。

### [Evaluation of Foundation Models and Class Imbalance Strategies for Amyloid Plaque Segmentation](https://doi.org/10.1109/embc60369.2026.11837780)

IEEE EMBC · 2026 · 研究 · AD病理

**斑块分割与少数类增强**　在病理切片上比较视觉基础模型与 CNN，并考察针对罕见斑块类别的增强方法。

**解读边界**　需按捐献者隔离切片并单独验证不同扫描仪和染色流程。

### [Generalizing Amyloid β Pathology from Postmortem Human Brains with Vision Foundation Models for Lesion Quantification](https://doi.org/10.64898/2026.10.05.26364184)

medRxiv · 2026 · 预印本 · AD病理

**ViTamyloid · 组织病理**　使用视觉基础模型适配器，从尸检组织中量化淀粉样病变，测试不同抗体与扫描条件下的表现。

**解读边界**　组织学定量的有效性不能直接推导到在体筛查或治疗反应预测。

## 血液与体液

### [Prediction of future Alzheimer's disease dementia using plasma phospho-tau combined with other accessible measures](https://pubmed.ncbi.nlm.nih.gov/34031605/)

Nature Medicine · 2021 · 研究 · 临床AD

**血浆与认知联合预测**　BioFINDER 中的 340 人和 ADNI 中的 543 人均有主观认知下降或轻度认知障碍。血浆磷酸化 tau 联合记忆、执行功能与 APOE 有助于预测四年内进展为 AD 痴呆。

**解读边界**　两队列分别使用 p-tau217 和 p-tau181，不能据此认定同一检测试剂和固定阈值已通过外部验证。

### [A two-step workflow based on plasma p-tau217 to screen for amyloid β positivity with further confirmatory testing only in uncertain cases](https://pubmed.ncbi.nlm.nih.gov/37653254/)

Nature Aging · 2023 · 研究 · AD病理

**两阶段风险分层**　在两组记忆门诊共 348 名轻度认知障碍者中，先用血浆 p-tau217 等估计 Aβ 阳性概率，仅对中间风险者追加脑脊液检测，有望减少确证检查。

**解读边界**　阈值会同时改变漏检数与复检量。应在新中心预先锁定阈值并报告两者。

### [Plasma proteomic profiles predict future dementia in healthy adults](https://pubmed.ncbi.nlm.nih.gov/38347190/)

Nature Aging · 2024 · 研究 · 混合终点

**血浆蛋白筛选与风险建模**　UK Biobank 纳入 52,645 名基线无痴呆者，随访发现 1,417 例新发痴呆。GFAP 等蛋白对全因痴呆、AD 及血管性痴呆的预测价值存在差别。

**解读边界**　随访中的诊断标签与 PET 或尸检确证的 AD 病理不能互换。

### [Development and validation of machine learning models with blood-based digital biomarkers for Alzheimer's disease diagnosis: a multicohort diagnostic study](https://pubmed.ncbi.nlm.nih.gov/40115175/)

eClinicalMedicine · 2025 · 研究 · 混合终点

**红外光谱与随机森林**　研究回顾 1,324 人的血浆光谱。模型区分 AD 与健康对照的表现优于区分 AD 与额颞叶痴呆或路易体痴呆。

**解读边界**　只报告健康对照任务会高估真实鉴别诊断表现。还需考察仪器和采样批次差异。

### [Evaluation of plasma p-tau217 for detecting amyloid pathology in a heterogeneous community-based cohort](https://pubmed.ncbi.nlm.nih.gov/40613474/)

Alzheimer’s & Dementia · 2025 · 研究 · AD病理

**高斯混合与逻辑回归**　Wake Forest 社区队列中 598 人有基线血浆数据，其中 307 人有 PET 参照。p-tau217 能识别 Aβ 阳性，但研究得出的阈值低于部分既有报告。

**解读边界**　仅部分参与者接受 PET，需要检查获得参照检测的选择偏差和外部阈值校准。

### [Alzheimer's Association Clinical Practice Guideline on the use of blood-based biomarkers in the diagnostic workup of suspected Alzheimer's disease within specialized care settings](https://pubmed.ncbi.nlm.nih.gov/40729527/)

Alzheimer’s & Dementia · 2025 · 规范 · AD病理

**临床指南 · GRADE**　阿尔茨海默病协会将分诊与替代确证检查区分开，分别规定检验性能要求。指南讨论专科中已有客观认知障碍且怀疑 AD 的人群。

**解读边界**　不涵盖无症状人群普筛。研究中较高的 AUC 不足以证明某个具体检测和阈值符合指南。

### [Prediction of continuous amyloid positron emission tomography with fluid measures of phosphorylated tau and β-amyloid](https://pubmed.ncbi.nlm.nih.gov/41326715/)

EMBO Molecular Medicine · 2026 · 研究 · AD病理

**连续 PET 负荷回归**　在 BioFINDER-2 和 BioFINDER-1 中，脑脊液 Aβ42/Aβ40 对识别阳性贡献较大，血浆 p-tau217 对阳性区间内的连续 PET 负荷预测更有帮助。

**解读边界**　区分阴阳性与估计阳性者的病理负荷需分别评测。横断面拟合不能验证个体纵向追踪能力。

### [A Two-Stage Plasma Biomarker Algorithm Reduces Amyloid PET Use and the p-Tau217 Gray Zone](https://pubmed.ncbi.nlm.nih.gov/42897700/)

Annals of Clinical and Translational Neurology · 2026 · 研究 · AD病理

**GRAD 两阶段逻辑回归**　GRAD 用 ADNI 的 145 名认知受损者开发，在 A4/LEARN 的 1,644 名认知未受损者中外测。给 p-tau217 灰区追加多指标模型可减少模拟 PET 转诊。

**解读边界**　开发和验证人群、PET 判定标准有差异。模拟节省费用仍需前瞻验证。

### [Cerebrospinal fluid proteomics in patients with Alzheimer's disease reveals five molecular subtypes with distinct genetic risk profiles](https://pubmed.ncbi.nlm.nih.gov/38195725/)

Nature Aging · 2024 · 研究 · AD病理

**脑脊液蛋白组分型**　研究比较 419 名 AD 参与者与 187 名对照，基于 1,058 种差异蛋白划分五种分子亚型。各组的遗传风险、脑萎缩和临床结局有所不同。

**解读边界**　亚型标签依赖蛋白面板和队列，不能直接用来预测谁对某种治疗有效。

### [Proteomics reveals three molecular subtypes of Alzheimer's disease with distinct progression patterns](https://pubmed.ncbi.nlm.nih.gov/41650025/)

Alzheimer’s & Dementia · 2026 · 研究 · AD病理

**蛋白组机器学习分型**　研究分析 ADNI 中 550 人的脑脊液蛋白与随访数据，识别出三种进展速度有别的亚型，另在三个独立队列中验证。

**解读边界**　与五亚型研究比较时应对齐检测平台、重叠蛋白和病例构成，不能只看簇数。

## 病理与组学

### [Interpretable classification of Alzheimer's disease pathologies with a convolutional neural network pipeline](https://pubmed.ncbi.nlm.nih.gov/31092819/)

Nature Communications · 2019 · 研究 · AD病理

**病理全切片与卷积网络**　研究从 43 张全切片标注超过 7 万个斑块候选区域，训练卷积网络区分淀粉样斑块与脑淀粉样血管病变，并生成空间置信图。

**解读边界**　图块数量远多于独立供体数。评估要按供体划分，避免同一切片的邻近区域跨集合。

### [Deep learning from multiple experts improves identification of amyloid neuropathologies](https://pubmed.ncbi.nlm.nih.gov/35484610/)

Acta Neuropathologica Communications · 2022 · 研究 · AD病理

**多专家共识监督**　研究比较五名专家的独立标注与共识标注，在不同机构的三种染色条件下评估淀粉样病变识别。共识模型在多种参照标准下较稳健。

**解读边界**　共识仍可能保留共同偏差。需要报告分歧最大的形态和各阅片者的表现。

### [Cellular communities reveal trajectories of brain ageing and Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/39198642/)

Nature · 2024 · 研究 · 基础研究

**BEYOND 细胞状态轨迹**　研究用 437 名老年供体前额叶的 165 万个细胞核表达谱重建细胞群变化，推断出一条通向 AD 痴呆的轨迹和另一条脑老化轨迹。

**解读边界**　横断面样本重建的轨迹并非同一人逐年观测所得，机制方向仍依赖模型假设。

### [AI-based characterization of Alzheimer's disease phenotypes from population-scale single-cell data](https://pubmed.ncbi.nlm.nih.gov/42778763/)

Nature Medicine · 2026 · 研究 · 基础研究

**PASCode 图注意力网络**　PASCode 将多种统计方法与图网络结合，在 PsychAD 的 584 名相关供体中为细胞与表型的关联打分，定位与病理和认知韧性相关的细胞亚群。

**解读边界**　供体表型参与构建监督信号。跨供体复现与独立数据验证比随机留出细胞更能说明推广能力。

### [Single-cell multiregion dissection of Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/39048816/)

Nature · 2024 · 研究 · 基础研究

**跨脑区基因模块发现**　研究覆盖 48 名供体的六个脑区及约 130 万个细胞核，利用基因模块分析发现与 AD 相关的细胞类型及脑区特异性表达变化。

**解读边界**　脑区和细胞嵌套于供体。把每个细胞当作独立病人会低估统计不确定性。

### [Cross-ancestry polygenic risk scores enhance Alzheimer's disease risk prediction in multiethnic cohorts](https://pubmed.ncbi.nlm.nih.gov/42522059/)

Alzheimer’s & Dementia · 2026 · 研究 · 混合终点

**跨祖源贝叶斯遗传评分**　研究整合欧洲、非洲、美洲混合祖源和东亚人群的遗传研究统计量。跨祖源模型在所测非欧洲人群中表现较好，评分也与认知和部分病理指标相关。

**解读边界**　相对排序的改善不能保证绝对风险校准。跨人群应用还需检查基线风险和样本重叠。

### [DeepPlaque: a scalable multimodal platform for Aβ pathology and cell analysis in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/42481826/)

EMBO Molecular Medicine · 2026 · 研究 · AD病理

**PlaqueNet 与空间蛋白组**　DeepPlaque 将三类 Aβ 斑块识别与周围细胞和蛋白信息结合，在致密核心及纤维状斑块附近观察到更多小胶质细胞。

**解读边界**　尸检组织中的空间共现无法确定先后顺序，也不能单独证明病变的细胞机制。

### [Epistatic Features and Machine Learning Improve Alzheimer's Disease Risk Prediction Over Polygenic Risk Scores](https://pubmed.ncbi.nlm.nih.gov/38788065/)

Journal of Alzheimer’s Disease · 2024 · 研究 · 临床AD

**遗传交互与非线性集成**　研究将遗传位点间的交互特征加入非线性集成模型，在交叉验证和独立留出集上比所比较的传统多基因风险评分更好地区分晚发 AD。

**解读边界**　仍需按祖源和家系检查泛化，同时在每个训练折内完成交互特征筛选。

## 影像与鉴别

### [Automatic classification of MR scans in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/18202106/)

Brain · 2008 · 研究 · 混合终点

**结构 MRI 与线性支持向量机**　对 T1 加权 MRI 的灰质图进行分类。研究测试了跨两个中心区分 AD 与正常衰老，也比较了有尸检证据的 AD 与额颞叶变性。

**解读边界**　经过筛选的两类病例较容易区分。真实记忆门诊还需处理其他病因、共病和无法判定的病例。

### [A Deep Learning Model to Predict a Diagnosis of Alzheimer Disease by Using 18F-FDG PET of the Brain](https://pubmed.ncbi.nlm.nih.gov/30398430/)

Radiology · 2019 · 研究 · 临床AD

**FDG-PET 与 InceptionV3**　在 ADNI 上训练后，研究用 40 人的独立测试集预测随访时的临床诊断，模型识别出其中全部 7 名最终诊断为 AD 的患者。

**解读边界**　独立测试中阳性病例只有 7 人，灵敏度很不稳定。FDG-PET 反映代谢变化，研究终点为临床诊断。

### [A deep learning model for detection of Alzheimer's disease based on retinal photographs: a retrospective, multicentre case-control study](https://pubmed.ncbi.nlm.nih.gov/36192349/)

The Lancet Digital Health · 2022 · 研究 · 混合终点

**双眼眼底照相与域适配**　研究用 6 项研究的眼底照片开发模型，另用 5 项研究测试。部分测试集还能按淀粉样蛋白 PET 结果进行分组。

**解读边界**　外部结果因队列而异。需区分临床痴呆分类与淀粉样蛋白阳性预测，单独检查眼病和图像质量的影响。

### [AI-based differential diagnosis of dementia etiologies on multimodal data](https://www.nature.com/articles/s41591-024-03118-z)

Nature Medicine · 2024 · 研究 · 混合终点

**多模态痴呆病因鉴别**　研究整合 9 个数据集的 51,269 名参与者，利用病史、用药、神经心理评估、功能和影像信息区分 10 类痴呆病因，并测试了输入缺失情形。

**解读边界**　多病因鉴别的平均表现可能掩盖少见病因的误差。需要逐病因检查校准，并在真实转诊流程中评估影响。

### [Convolutional neural networks for classification of Alzheimer's disease: Overview and reproducible evaluation](https://pubmed.ncbi.nlm.nih.gov/32417716/)

Medical Image Analysis · 2020 · 综述 · 临床AD

**系统综述与统一复现实验**　研究先固定数据划分与模型选择流程，再比较多种 T1 MRI 卷积网络。复现实验中，卷积网络未优于使用体素特征的支持向量机。

**解读边界**　结论受所测网络和人群限制。外部人群的入组条件和人口特征变化会影响模型表现。

## 病程与分型

### [A data-driven model of biomarker changes in sporadic Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/25012224/)

Brain · 2014 · 研究 · 混合终点

**概率事件模型**　在 285 名 ADNI 参与者中，模型根据 14 项生物标志物与认知指标估计异常出现的顺序和不确定性，并以阶段预测后续诊断变化。

**解读边界**　不同亚组的顺序估计存在差异。群体模型推断的先后顺序无法确定某个个体的发病时间。

### [Uncovering the heterogeneity and temporal complexity of neurodegenerative diseases with Subtype and Stage Inference](https://pubmed.ncbi.nlm.nih.gov/30323170/)

Nature Communications · 2018 · 研究 · 混合终点

**SuStaIn 分型与分期**　利用横断面影像同时推断亚型与进展阶段，在 AD 数据中识别出 3 类区域性神经退变模式。纳入分型与分期有助于预测诊断转变。

**解读边界**　横断面重建的时间顺序依赖模型假设。需通过重复扫描核实每个亚型的纵向变化与稳定性。

### [Four distinct trajectories of tau deposition identified in Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/33927414/)

Nature Medicine · 2021 · 研究 · AD病理

**tau PET 时空轨迹与网络扩散**　对 1,612 人的 tau PET 进行建模，识别出边缘系统为主、内侧颞叶相对保留、后部和外侧颞叶 4 种模式，并用另一示踪剂的独立样本复现。

**解读边界**　影像轨迹与认知结局的关联支持进一步分层研究，不能据此判定不同亚型的治疗效果。

### [The Alzheimer's Disease Prediction Of Longitudinal Evolution (TADPOLE) Challenge: Results after 1 Year Follow-up](https://www.melba-journal.org/papers/2021%3A019.html)

Machine Learning for Biomedical Imaging · 2021 · 研究 · 混合终点

**TADPOLE 前瞻预测评测**　33 个团队提交 92 种算法，预测 219 人的诊断、ADAS-Cog13 与脑室体积。一年随访分析中，没有同一个提交在全部终点上最优。

**解读边界**　任务要求生成五年的逐月预测，首年随访报告无法证明五年预测准确性。ADNI 内前瞻验证仍需跨队列复现。

### [A 2 year multidomain intervention of diet, exercise, cognitive training, and vascular risk monitoring versus control to prevent cognitive decline in at-risk elderly people (FINGER): a randomised controlled trial](https://pubmed.ncbi.nlm.nih.gov/25771249/)

The Lancet · 2015 · 研究 · 混合终点

**FINGER 多领域预防随机试验（非 AI）**　研究将 1,260 名有风险的老年人随机分组。两年后，饮食、运动、认知训练和血管风险监测联合干预组的综合认知得分改善略高于对照组。

**解读边界**　试验的主要终点是认知测验变化，未证明 AD 发病率下降。研究也没有检验 AI 个性化干预策略。

## 数字表型

### [Linguistic Features Identify Alzheimer's Disease in Narrative Speech](https://pubmed.ncbi.nlm.nih.gov/26484921/)

Journal of Alzheimer’s Disease · 2016 · 研究 · 临床AD

**图片描述的语言与声学特征**　DementiaBank 的叙述任务中，研究用转写文本和音频特征区分临床 AD 与对照，归纳出语义、声学、句法和信息表达 4 个因素。

**解读边界**　同一说话人可能贡献多条叙述。复现时需按人划分，并检验在其他语言和非图片描述任务上的表现。

### [Linguistic markers predict onset of Alzheimer's disease](https://pubmed.ncbi.nlm.nih.gov/33294808/)

EClinicalMedicine · 2020 · 研究 · 临床AD

**书面描述与远期风险预测**　研究从弗雷明汉心脏研究的书面看图描述提取语言特征。80 人留出测试集中，认知正常时期的书写特征与未来 AD 临床诊断有关。

**解读边界**　测试集按后续发病情况平衡取样，不能直接估计社区阳性预测值。研究分析的是书面文字，不能外推到声音特征。

### [Diagnostic performance of actigraphy in Alzheimer's disease using a machine learning classifier - a cross-sectional memory clinic study](https://pubmed.ncbi.nlm.nih.gov/40399918/)

Alzheimer’s Research & Therapy · 2025 · 研究 · 混合终点

**一周活动监测与逻辑回归**　研究用居家运动传感器提取昼夜节律及活动特征。在这一记忆门诊样本中，模型区分 AD 与其他特定病因的表现优于区分 AD 与健康对照。

**解读边界**　单中心横断面结果受运动障碍和生活习惯影响。需另行验证能否预测认知变化。

## 电子病历

### [Development and Validation of eRADAR: A Tool Using EHR Data to Detect Unrecognized Dementia](https://pubmed.ncbi.nlm.nih.gov/31612463/)

Journal of the American Geriatrics Society · 2020 · 研究 · 全因痴呆

**eRADAR 漏诊识别**　将 4,330 人的研究访视与常规病历关联，用既往两年的症状、诊断、药物与就医模式，寻找研究评估已发现但病历尚未记录的痴呆。

**解读边界**　该任务识别已存在的漏诊。模型用于未来发病预测或区分具体痴呆病因时需要重新验证。

### [Leveraging electronic health records and knowledge networks for Alzheimer's disease prediction and sex-specific biological insights](https://pubmed.ncbi.nlm.nih.gov/38383858/)

Nature Aging · 2024 · 研究 · 临床AD

**随机森林与 SPOKE 知识网络**　研究用旧金山加州大学的病历预测未来 AD 诊断，并借助知识网络生成性别相关的生物学假设。预测时点越接近确诊，区分能力越高。

**解读边界**　记录诊断的时间可能晚于症状出现。预测性关联和网络中的共同基因都不足以证明干预靶点有效。

### [Development and validation of a dementia risk score in the UK Biobank and Whitehall II cohorts](https://pubmed.ncbi.nlm.nih.gov/37603383/)

BMJ Mental Health · 2023 · 研究 · 全因痴呆

**UKBDRS 风险分层与竞争风险回归**　在 UK Biobank 中筛选年龄、教育、血管风险及社会因素等 11 项预测变量，构建新发痴呆风险评分，并在 Whitehall II 队列验证。

**解读边界**　两队列均来自英国。筛选出的预测变量未必能被干预，风险排序也无法直接推断预防措施的个体获益。

### [Electronic health record-based prediction models for dementia detection: a systematic review of model performance and quality](https://pubmed.ncbi.nlm.nih.gov/41967052/)

Journal of the American Medical Informatics Association · 2026 · 综述 · 全因痴呆

**电子病历模型系统综述**　综述纳入 56 项研究的 434 个痴呆预测模型，其中 47 个接受外部验证。多数研究依赖诊断编码，校准评估较少，作者将所有模型判为高偏倚风险。

**解读边界**　综述检索截至 2024 年 7 月。诊断识别和预后预测的任务不同，不能将模型区分度直接横向排名。

## 评估规范

### [Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's Association Workgroup](https://pubmed.ncbi.nlm.nih.gov/38934362/)

Alzheimer’s & Dementia · 2024 · 规范 · AD病理

**2024 年阿尔茨海默病协会工作组标准**　工作组以生物学过程界定 AD，并将生物学分期与临床分期结合。设计评测时应分别编码疾病病理、临床症状和功能受损。

**解读边界**　框架未规定完整诊疗流程。不能仅凭一般认知测验阳性、模型高分或未经验证的血液指标认定 AD 病理。

### [PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods](https://pubmed.ncbi.nlm.nih.gov/40127903/)

BMJ · 2025 · 规范 · 混合终点

**PROBAST+AI 偏倚与适用性审查**　工具分别评判模型开发的质量与模型评估的偏倚风险，并检查适用性。四个领域涵盖参与者与数据来源、预测变量、结局及分析。

**解读边界**　应围绕目标人群、预测时间和使用场景逐项说明依据。不能用一个总分代替适用性判断。

### [TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods](https://pubmed.ncbi.nlm.nih.gov/38626948/)

BMJ · 2024 · 规范 · 混合终点

**TRIPOD+AI 预测模型报告清单**　27 个主条目指导回归和机器学习预测研究报告开发及验证过程，涵盖研究设计、结果、开放科学和患者及公众参与等内容。

**解读边界**　报告完整与偏倚风险要分别评估。填写清单无法证明模型通过外部验证或改善患者结局。

[正式更正](https://doi.org/10.1136/bmj.q902)　TRIPOD+AI 更正了作者单位信息，未涉及报告清单。

### [Effect of data leakage in brain MRI classification using 2D convolutional neural networks](https://pubmed.ncbi.nlm.nih.gov/34799630/)

Scientific Reports · 2021 · 研究 · 混合终点

**MRI 切片泄漏与随机标签对照**　作者给 OASIS 衍生数据随机分配标签后，按切片切分仍得到约 96.00% 的准确率，按受试者切分则回到约 50.00%。

**解读边界**　该数值来自特定实验。评测应先隔离受试者，再生成切片或增强样本，并检查重复扫描。
