# 评测数据与复算

[English](README.md) · [当前分工表](routing.csv) · [选型依据](../EVIDENCE.zh-CN.md) · [行业指南](../INDUSTRY.zh-CN.md)

## v0.8.0 数据表

| 文件 | 内容 |
| --- | --- |
| [routing.csv](v0.8.0/routing.csv) | 决策树中的 37 个任务节点和 13 项适用条件，包含中英文标签、验收条件和四档默认。[预设指引](../plugins/codex-agent-presets/profiles/)提供其他有条件的备选。 |
| [observations.csv](v0.8.0/observations.csv) | 58 组评测数据中的 573 条标准化记录，保留得分、费用、耗时、风险及发布方链接。 |
| [charts.json](v0.8.0/charts.json) | 插件面板 20 项评测图表的离线输入，含六个行业指数。 |
| [codex-costs.csv](v0.8.0/codex-costs.csv) | 三项原生 Codex 评测的平均 token 数、单价、成绩及两种 API 费用估算，保留上一代 Astra 的版本对照。 |
| [selection-tasks.csv](v0.8.0/selection-tasks.csv) 与 [initial.csv](v0.8.0/initial.csv) | 任务与评测的对应关系，及按公式得到的四档初选。 |
| [sensitivity.csv](v0.8.0/sensitivity.csv) | 单项评测中改用线性距离或移除端点的初选变化。 |
| [reviewed.csv](v0.8.0/reviewed.csv) 与 [changes.csv](v0.8.0/changes.csv) | 旧默认、公式初选、复核后选型及理由。另列变更选型的同口径数值对照，缺测的旧组合留空。 |

从仓库根目录用 Python 3 离线核对公式初选、端点敏感性、费用估算、图表数值和分工表。

```sh
python3 -B benchmarks/v0.8.0/replay.py
```

脚本只读取这里提供的数据表，以发布方观测值为输入。评测运行口径与复核判断见对应说明。[选型依据](../EVIDENCE.zh-CN.md) · [AA 代理评测方法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [AA 专项评测方法](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [Vals Index](https://www.vals.ai/benchmarks/vals_index)

## 选型方法

按验收条件匹配任务。任务表的 `main` 用于公式初选，`checks` 提供旁证。综合分与组成评测分开使用，不同运行环境分别比较。原生分项分别复算普通输入与缓存读取两种费用情景。

1. 在同一项评测中，先比较同时有成绩和成本数据的组合。取最便宜的组合为 `L`，同价取高分。最高分的组合为 `H`，同分取低价。得分为 `Q`、费用为 `C` 时，计算 `dQ = (Q_H − Q) / (Q_H − Q_L)` 与 `dC = log2(C/C_L) / log2(C_H/C_L)`。单点同时在质量与费用上占优时直接比较支配关系。
2. 取 `dQ² + w × dC²` 最小的组合。Balance 的 `w = 1`，Economy 为 `2`，Quality 为 `0.5`，Extra Quality 为 `0.25`。所有有成本数据的组合均参加比较，四档沿用同一尺度表达不同偏好。
3. 同一任务对应多项主要评测时，每两个组合只在双方都有得分和费用的评测中比较，等权平均距离差。仅在能和所有有成本数据的其他组合比较且未落败时列为初选。并列、循环与对照不足均单独标明。复算也对照线性距离 `dQ + w × dC`。
4. 最后检查任务匹配、端点敏感性、风险、耗时及原默认。改选证据不足时保留原分工。实际验收仍以任务要求为准，较高的得分只说明相应评测设置下的表现。[变更与例子](../EVIDENCE.zh-CN.md#080-的选型变化)

### 观测口径

- `id` 标识一组比较，`panel` 标识评测或指标视图，`q` 保留发布方的 `unit`。`fraction` 的 0.6 展示为 60%，Elo 等分值保留原单位。`basis=measured` 表明成绩属于所列代际，费用和时长各有口径。`basis=floor` 表示同档位前代成绩，`source_model` 标明实际模型，费用和耗时留空。缺测行和缺价成绩都不进入成本比较。
- `usd` 是发布方每题、每次测试或组合单位的美元费用，按可用的报告费用或来源公式复算。例如 Arena 用每次对战中位数，AA 行业指数用组合加权成本。Briefcase 的呈现、分析及评分项得分共用总评测成本。同面板内对照费用。[AA 费用口径](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [行业权重](https://artificialanalysis.ai/methodology/capability-indexes)
- `FC`、`QA` 与 `Terminal` 行的 `cache` 有两种值。`0` 将全部平均输入按普通输入计价，`1` 按缓存读取计价。两种均用 Standard 短上下文每百万 token 单价计算 `(输入量 × 输入价 + 输出量 × 输出价) / 1,000,000`。这些情景未计缓存写入、长上下文或订阅价格。原生分项耗时缺失，综合榜耗时只适用于综合结果。[Codex 复算输入](v0.8.0/codex-costs.csv) · [AA Codex](https://artificialanalysis.ai/agents/coding-agents/codex) · [OpenAI 价目](https://developers.openai.com/api/docs/pricing#latest-models)
- `seconds` 和 `time_basis` 标明实测或估算。图表使用 Codex 综合榜的平均代理运行时间，及有公布数据的 Vals 每题平均耗时。AA 的端点速度估时留在 CSV 供参考。`risk_metric` 和 `risk` 标明风险指标，如 AutomationBench 的违规事件总数和 Harvey 的每个已检查任务实质记录错误数。严格通过指标已考虑否决性错误，公式不重复扣分。[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) · [Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa)

## 历史评测

历史版本各自使用当时的模型代际、分工、计分和价格。为便于复算，保留原有路径。

| 数据集 | 历史表格 |
| --- | --- |
| 0.7.0 至 0.7.3 比较 | [0.7.0 分工](routing-0.7.0.csv) · [0.7.1 分工](routing-0.7.1.csv) · [0.7.2 分工](routing-0.7.2.csv) · [0.7.1 观测](routing-evidence-0.7.1.csv) · [6.2 得分与费用](quality-6.2.csv) · [任务对照](task-tradeoffs-6.2.csv) · [其他补充结果](benchmark-refresh-6.2.csv) · [Codex 综合榜](codex-agent-2.1.csv) · [前端](frontend.csv) · [发布数据](gpt-6.2-launch.csv) · [其他发布方](publisher-observations-6.2.csv) |
| 0.8.0 之前的行业证据 | [AA 行业指数](aa-capability-indexes.csv) · [组成权重](aa-capability-weights.csv) · [分项结果](aa-industry-task-results.csv) |
| 0.5.0 基线 | [观测](data/observations.csv) · [费用输入](data/cost-inputs.csv) · [组成指标](data/components.csv) · [来源](data/sources.json) · [预设](presets.json) · [比较](results/comparisons.csv) · [取舍](results/profile-tradeoffs.csv) · [费用检查](results/cost-checks.csv) · [摘要](results/summary.json) |

从仓库根目录运行历史复算。

```sh
python3 -B benchmarks/evaluate.py --output-dir /tmp/codex-preset-analysis
python3 -B benchmarks/compare_routing.py --output /tmp/codex-v0.7.0-tradeoffs.csv
python3 -B benchmarks/compare_budget.py --output /tmp/codex-v0.7.0-budgets.csv
python3 -B benchmarks/compare_refresh.py > /tmp/codex-v0.7.0-refresh.csv
```

0.5.0 基线复算来源费用，给出帕累托前沿和条件偏好区间。0.7.0 脚本比较历史分工、预算区间与补充评测。区间公式、费用口径及原 6.2 面板分类的复核命令见历史指南。[v0.7.3 评测指南](https://github.com/CyberChun0329/codex-agent-presets/blob/v0.7.3/benchmarks/README.zh-CN.md)
