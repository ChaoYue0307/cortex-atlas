# Cortex Atlas · 阿尔茨海默病 AI 研究图谱

[GitHub](https://github.com/ChaoYue0307/cortex-atlas) · [研究网站](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/) · [在线试答](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#pilot) · [研究路线](docs/Agenda.md) · [检索和核查说明](docs/Methods.md) · [每周核查](docs/Weekly.md) · [更新记录](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#updates)

截至 2026 年 12 月 28 日的中文研究索引。适合寻找相关工作、选择可申请的数据、识别评测缺口和起草实验方案。包含相关痴呆与轻度认知障碍研究，务必按结局区分。此版本是一份有明确检索边界的研究快照，未逐篇完成全文系统综述或独立临床评审。

| 内容 | 范围 | 入口 |
|---|---|---|
| 大模型与 Agent | 75 项，涵盖基础模型、科研与临床智能体、推理及关键对照，已计入精选文献 | [专题](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#focus) |
| 药物与新疗法 | 23 个方向，关联 74 篇文献与 48 条登记，均与其他栏目重叠 | [导读](docs/Therapies.md) · [在线专题](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy) |
| 临床试验 | ClinicalTrials.gov 于 2026-12-22 处理的 2,205 条筛选记录，含历史、非药物和照护试验 | [筛选规则](docs/Registry.md) · [试验索引](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#trials) |
| TrialScope-AD | 16 篇临床论文，12 组配对题，24 个判断 | [离线评分器](txpilot/README.md) |
| 精选文献 | 173 篇，其中 39 篇按预印本版本解读。含临床试验、规范等参照资料 | [解读](docs/Papers.md) · [BibTeX](dist/references.bib) |
| 数据资源 | 50 项，含药物与靶点数据库、队列、语料、门户及挑战数据，来源可能重叠 | [目录](docs/Datasets.md) |
| 基准与评测方案 | 43 项，区分历史赛事、论文评测、未完成项目 | [目录](docs/Benchmarks.md) |
| 研究提案 | 26 项，每项附先例、实验设计、对照、指标和停止条件 | [全文](docs/Proposals.md) |
| 原始候选 | 12 月 27 日完整快照 10,243 条，暂停展示 1 条，可检索 10,242 条。来源为 Europe PMC 与 arXiv 的题录，含 785 条语言模型等相关检索命中 | [记录](dist/data/candidates.json) · [检索式](dist/data/search.json) |
| EvidenceShift-AD | 12 篇公开文献，6 组配对问题，12 个判断 | [评分器说明](prototype/README.md) · [扩大评测的方案](docs/Protocol.md) |

**12 月 28 日复核**　[联合治疗与主要比较](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#papers/cognite) · [跨年龄人群的证据](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/reposition) · [候选快照的暂停展示规则](docs/Methods.md#候选快照复核)

## 药物发现和疗法研究，从哪里切入？

- [候选药物与反证](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/drug-agent)　检验 Agent 能否识别重复样本、主动对照和证据缺口。
- [Tau 与核酸干预](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#therapy/tau-rna)　对照早期标志物、后续登记和公司披露，核对主要终点。
- [试验家族去重](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#proposals/trial-lineage)　把多篇报告还原成可核查的独立证据。见[研究路线](docs/Agenda.md)。
- [临床证据判断题](https://cortex-atlas-ad.chaoyue0307.chatgpt.site/#txpilot)　适合先做模型错误分析。题目公开，未经过临床专家独立复核，不能当成正式盲测成绩。

## 三个最值得先验证的问题

1. **证据更新**　新试验与旧观察研究涉及不同人群或终点时，模型能准确更新一条判断，同时保留另一条吗？仓库已包含可离线运行的原型。
2. **研究可行性**　将同一项研究所需的关键时间信息隐藏，智能体能否发现数据已不足以验证原假设？同时评价不当结论和过度拒答。
3. **照护记忆**　当事人撤回同意后，系统能否停止相关动作，又保留其他被允许的协助？第一阶段只用虚构事件和模拟工具。

这些是待验证的研究提案。最近研究可能已经覆盖部分设计，正式立项前应重跑检索并核查新版本。

## 本地运行

需要 Python 3.10 或更高版本。网站与离线评分示例无需外部 API、模型权重或患者数据。用 `git clone https://github.com/ChaoYue0307/cortex-atlas.git` 克隆，或进入解压后的项目目录。也可从下载的 Git 文件运行 `git clone Cortex-Atlas.bundle cortex-atlas` 后进入新目录。

```bash
python3 -B prototype/demo.py
python3 -B txpilot/score.py
python3 -B -m unittest discover -s tests -v
python3 -B -m unittest discover -s prototype -v
python3 -B -m unittest discover -s txpilot -v
python3 tools/derive.py
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

浏览器打开 http://127.0.0.1:8080/ 。从源码运行时，若需生成网页内的自下载文件，安装 Git 后运行 `python3 tools/release.py`。发布包不递归包含自身。

## 维护和引用

编辑 `dist/data/` 下的精选数据，试验登记按 [Registry.md](docs/Registry.md) 更新。更新题目时同步编辑 `prototype/` 、`txpilot/` 和 `docs/Teaching-notes.json`。运行 `tools/derive.py` 重建 Markdown、BibTeX 和网页试答。检索脚本单独更新候选层，不自动改动研究结论。详细步骤见 [Methods.md](docs/Methods.md)。

学术引用请回到论文原文，核实作者顺序、最终版本、发表年份、卷期页码与更正。BibTeX 供初步导入，题录服务可能简写姓名或截断合作组。文献与数据的权利、授权和再分发条件由各自来源规定。本项目只提供导航、研究性分析与公开书目信息，未授予任何受限数据权限。网页脑图是生成式插画。所有示例均不构成临床评估或医疗建议。
