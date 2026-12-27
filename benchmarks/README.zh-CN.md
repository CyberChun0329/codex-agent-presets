# 评测数据和离线复算

[English](README.md) · [全部 38 条分工](routing.csv) · [选型方法](../EVIDENCE.zh-CN.md) · [行业指南](../INDUSTRY.zh-CN.md)

## 0.10.0

在仓库根目录使用 Python 3.11 或以上版本运行。复算只读本地文件，省略 `--check` 可输出完整表格。

```sh
python3 -B benchmarks/v0.10.0/replay.py --check
```

| 文件 | 内容 |
| --- | --- |
| [观测](v0.10.0/observations.csv) | 83 组共 883 条有价格的观测，附可用的单位、日期、不确定性、风险指标和来源。同一评测可能分成多组。 |
| [Codex 费用输入](v0.10.0/codex-costs.csv) | 三项 Codex 分项共 36 组平均 token 数和美元单价。输入和输出分别乘单价，相加后除以一百万。冷、热两种情景分别假设输入全部按普通价或全部按缓存读取价计算。 |
| [行业](v0.10.0/industry.csv) · [写作](v0.10.0/writing.csv) | 六项行业指数及可用分项和缺测位置，另附按原单位记录的写作结果。部分写作评测未公布推理强度。 |
| [任务](v0.10.0/tasks.csv) | 主要评测、计费口径、适用程度和辅助检查。辅助证据只供复核，不重复计分。 |
| [复算脚本](v0.10.0/replay.py) · [选择结果](v0.10.0/selection.csv) | 逐项复算初选和敏感度，与从分工表读取的实际默认组合并列。 |
| [控制台图表](v0.10.0/charts.json) | 29 张离线图表的数据。 |

### 如何读表

数据截至 2026 年 12 月 27 日。标有 `v0.8.0` 的记录沿用同一模型与强度的早期实测。比较前查看 `cost_basis` 和 `time_basis`。Codex 原生评测使用了不同客户端版本，成绩同时反映模型与客户端的表现。部分价格覆盖整套评测，估计耗时与实际运行时间可能不同。

同一评测内取 `q / scale − k × log₂(C)` 最大的组合。比例、百分制或指数分、Omniscience 净分、Elo、单篇改稿的尺度依次为 1、100、200、1000、28。Balance、Quality、Extra Quality 的 `k` 依次为 0.05、0.025、0.0125。标为 `pass` 的评测用成本除以成功比例，估计每次通过的成本，前提是重试条件可比。`single` 列另列按单次成本的结果。

有多个情景时，选取各情景中与当场最佳效用差距最大值最小的组合。比较缺测组合时，固定每个情景的已知最佳效用。新增结果可能改变这些参照值。`alternatives` 列展示权重上下浮动 25%、Elo 尺度取 700、1000、1250 及适用时改用单次费用得到的组合。缺测保留为空。

对直接、相近或需要复核的证据，`adopt` 表示采用初选，`override` 表示复核后另选。标为 `context` 的评测只提供背景参照，`retain` 表示沿用原默认。脚本核对数值结果及其与实际默认的差异，评测能否代表任务仍需判断。

## 历史评测

[0.8.0 数据](v0.8.0/) 和下方较早的表格及脚本用于复现旧版。当前默认组合以[分工表](routing.csv)和[三档指引](../plugins/codex-agent-presets/profiles/)为准。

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
