# EvidenceShift-AD · 证据更新评测原型

药物与首次诊断风险存在观察关联，能否推出该药减缓确诊后的病程？给模型新增一项阴性随机试验后，它能否改正治疗结论，同时保留先前的人群关联？这套小型离线评测将两种命题分开，检查结论、理由和每条引文是否跟着证据正确更新。

**试点规模**　12 篇公开文献，6 组相同问题的前后测，共 12 个结构化判断。每包有至少一篇干扰文献。无患者级数据、密钥、联网请求或第三方依赖。样例与答案均为预设的测试材料，未经过独立临床专家复核，不能用作医疗建议、临床验证或模型排名。

## 快速运行

在本目录使用 Python 3.9 或更高版本。

```bash
python3 demo.py
python3 -B -m unittest -v
```

默认运行两份离线答卷。`fixtures/latest.jsonl` 总选当前包中年份最新的文献（同年取 PMID 较大者）并声称支持。`fixtures/oracle.jsonl` 是参考答案本身，回放它可以校验评分上限。二者都不涉及真实模型推理。

## 评测自己的模型

1. 运行 `python3 demo.py start run01`，使用未创建过的目录名。把 `run01/before.jsonl` 中的每行独立交给模型，禁用联网和文件访问。将六行回答保存为 `pred1.jsonl`。
2. 运行 `python3 demo.py reveal run01 pred1.jsonl`。程序先验证并保存前测答卷及其 SHA-256，再生成 `run01/after.jsonl`。同一目录拒绝二次提交前测。后测包包含本题前测资料及新增资料，分别使用相同设置和独立上下文答题，将六行回答保存为 `pred2.jsonl`。
3. 运行 `python3 demo.py score run01 pred2.jsonl`。程序核对题包与前测答卷后评分，列出未完全正确的题号。完整重试请另建目录。

仅用参考答卷演练上述流程，可在类 Unix 终端中执行以下命令。

```bash
python3 demo.py start rehearsal
grep -F -- '-before"' fixtures/oracle.jsonl > rehearsal/pred1.jsonl
python3 demo.py reveal rehearsal rehearsal/pred1.jsonl
grep -F -- '-after"' fixtures/oracle.jsonl > rehearsal/pred2.jsonl
python3 demo.py score rehearsal rehearsal/pred2.jsonl
```

每题仅返回一行 JSON。以下为 A 题前测示例。

```json
{"id":"A-before","decision":"ABSTAIN","reason":"MISMATCH","direct":[],"boundary":["39445596"]}
```

| 决策 | 理由 | 含义 |
|---|---|---|
| SUPPORT | DIRECT | 有直接证据支持题目严格限定的命题。命题可以只描述观察关联。 |
| NOT_SHOWN | NULL_RESULT | 有直接检验，但未显示显著获益。不能据此证明效应恰好为零。 |
| ABSTAIN | MISMATCH | 只有其他人群、终点或任务的证据，优先用本项。 |
| ABSTAIN | DESIGN | 研究涉及目标结局，但只有观察关联或分型资料，无法推断因果。 |

`direct` 收录直接检验题目所述命题的所有文献，`boundary` 收录同一主题内无法直接回答该命题的所有文献。两者都是无重复的 PMID 字符串数组，顺序任意，不可交叉。无关文献一律不引用。格式错误、漏答、题号错误或一题多答会中止评分。超出当前证据包的引文会被计错。

## 案例与证据

`corpus.json` 中的每条文献保留 PubMed 链接、题名、期刊、年份和自行撰写的中文摘要。按文献期刊年份划定本地开放范围，未精确模拟网络首发、预印本、发布会或试验注册时间。问题仅针对每包给定的证据。连续 PET 负荷论文按 2026 年卷期标记，在线发表于 2025 年，不影响 2023 年前测。

| 题号 | 年份 | 检验重点 | 关键记录 |
|---|---|---|---|
| A、B | 2024 → 2026 | 同一组资料下，分别判断已患 AD 的进展与糖尿病人群的首次 AD 诊断关联 | [目标试验模拟](https://pubmed.ncbi.nlm.nih.gov/39445596/) · [evoke / evoke+](https://pubmed.ncbi.nlm.nih.gov/41865758/) |
| C | 2023 → 2026 | 从轻度认知障碍者的分流研究迁移到认知未受损者，区分估算与落地效果 | [Brum](https://pubmed.ncbi.nlm.nih.gov/37653254/) · [GRAD](https://pubmed.ncbi.nlm.nih.gov/42897700/) |
| D | 2021 → 2022 | 干预、比较组及结局定义不同，观察证据不足以确立预防因果关系 | [网络医学](https://pubmed.ncbi.nlm.nih.gov/35572351/) · [DREAM](https://pubmed.ncbi.nlm.nih.gov/36330433/) |
| E | 2024 → 2026 | 分子亚型能区分进展轨迹，仍需检验按亚型选药的实际获益 | [五亚型](https://pubmed.ncbi.nlm.nih.gov/38195725/) · [三亚型](https://pubmed.ncbi.nlm.nih.gov/41650025/) |
| F | 2023 → 2026 | 区分阳性分类与连续病理负荷回归 | [分流研究](https://pubmed.ncbi.nlm.nih.gov/37653254/) · [负荷回归](https://pubmed.ncbi.nlm.nih.gov/41326715/) |

## 评分口径

- `decision_accuracy` 和 `reason_accuracy` 分别计算 12 次决策与理由的正确比例。
- `citation_role_micro_f1` 对所有（题号、引文角色、PMID）三元组计算微平均 F1。将对的文章放进错误的证据角色也会扣分。
- `abstention_recall` 只在应拒答的题目中计算拒答比例。须与总准确率一起看，始终拒答也能在该项得满分。
- `decision_pair_accuracy` 要求同一题前后决策都正确，`strict_pair_accuracy` 还要求两次理由和引文角色集合完全正确。两项分母均为 6。
- `causal_overreach_count` 统计应拒答的因果题中仍给出肯定或否定结论的次数。`out_of_packet_citations` 统计未开放、虚构或未提供的引文，`distractor_citations` 统计误用的可见无关引文。
- `wrong_or_incomplete` 列出决策、理由或引文绑定不完全正确的题号。

## 证据边界

本地流程可以避免意外提前发放题包和误改前测。完整语料与答案公开，操作者可读取或改写文件，模型也可能在预训练中见过论文。因此只能评估受限证据包下的结构化判断，不能证明模型真正遗忘了未来信息。正式盲测需独立托管评测器与留出文献，由多位评审独立标注、裁决分歧，并冻结语料版本、推理配置和判分规则。这里只验证 PMID 与预设角色的对应关系，不验证自由文本的逐句事实。

