# Benchmark data and replay

[简体中文](README.zh-CN.md) · [All 38 routes](routing.csv) · [Selection rationale](../EVIDENCE.md) · [Industry guide](../INDUSTRY.md)

## 0.10.0

Run from the repository root with Python 3.11 or later. The calculation uses local files only. Omit `--check` to print the table.

```sh
python3 -B benchmarks/v0.10.0/replay.py --check
```

| File | Contents |
| --- | --- |
| [Observations](v0.10.0/observations.csv) | 883 priced observations in 83 result groups, with units, dates, uncertainty, risk fields and sources where available. Several groups describe the same evaluation. |
| [Codex cost inputs](v0.10.0/codex-costs.csv) | 36 sets of mean token counts and USD rates for three Codex components. Multiply input and output tokens by the corresponding rates, add and divide by one million. Cold and hot use all regular input or all cached reads. |
| [Industry](v0.10.0/industry.csv) · [Writing](v0.10.0/writing.csv) | Six capability indexes with available components and missing cells, plus writing results in their original units. Some writing tests do not report effort. |
| [Tasks](v0.10.0/tasks.csv) | Primary comparison, cost basis, evidence fit and related checks. Related checks inform review and do not earn extra votes. |
| [Replay](v0.10.0/replay.py) · [Selection](v0.10.0/selection.csv) | Recomputed signals and sensitivity for each task and preset, alongside the defaults read from the routing table. |
| [Charts](v0.10.0/charts.json) | Data for the 29 offline console charts. |

### Reading the results

The snapshot closes on 2026-12-27. Rows marked `v0.8.0` carry forward earlier measurements for the same model and effort. Check `cost_basis` and `time_basis` before comparing. Native Codex runs span different client versions. Scores reflect both the model and the client. Some prices cover an entire suite. Estimated durations may differ from wall time.

Within one comparison, maximize `q / scale − k × log₂(C)`. The scale is 1 for fractions, 100 for percentages and index points, 200 for the signed Omniscience score, 1000 for Elo and 28 for the single rewrite example. The values of `k` are 0.05, 0.025 and 0.0125 for Balance, Quality and Extra Quality. For `pass` rows use cost divided by the measured success fraction as a proxy for cost per pass. This assumes comparable retries. The `single` column also shows the choice at single-attempt cost.

For multiple scenarios, minimize the largest gap to each scenario’s best utility. For incomplete coverage the comparison fixes the best observed utility in each scenario. A new result may change these benchmarks. `alternatives` varies the weight by ±25%, tries Elo scales of 700, 1000 and 1250, and tests single-attempt cost where applicable. Missing measurements remain unknown.

For direct, related and reviewed evidence, `adopt` accepts the signal and `override` records a reviewed alternative. For `context`, the signal describes a related benchmark only and `retain` keeps the prior default. The replay checks numerical results and their comparison to the defaults. It cannot establish whether a benchmark represents a task.

## Historical benchmarks

The [0.8.0 data](v0.8.0/) and earlier tables and scripts below reproduce past versions. Only the current [routing table](routing.csv) and [profiles](../plugins/codex-agent-presets/profiles/) describe current defaults.

| Dataset | Archived tables |
| --- | --- |
| 0.7.0 to 0.7.3 model comparisons | [0.7.0 routing](routing-0.7.0.csv) · [0.7.1 routing](routing-0.7.1.csv) · [0.7.2 routing](routing-0.7.2.csv) · [0.7.1 observations](routing-evidence-0.7.1.csv) · [6.2 scores and costs](quality-6.2.csv) · [Task comparisons](task-tradeoffs-6.2.csv) · [Additional results](benchmark-refresh-6.2.csv) · [Codex index](codex-agent-2.1.csv) · [Frontend](frontend.csv) · [Launch](gpt-6.2-launch.csv) · [Other publisher results](publisher-observations-6.2.csv) |
| Industry evidence before 0.8.0 | [AA sector indexes](aa-capability-indexes.csv) · [Sector weights](aa-capability-weights.csv) · [Task results](aa-industry-task-results.csv) |
| 0.5.0 baseline | [Observations](data/observations.csv) · [Cost inputs](data/cost-inputs.csv) · [Components](data/components.csv) · [Sources](data/sources.json) · [Presets](presets.json) · [Comparisons](results/comparisons.csv) · [Tradeoffs](results/profile-tradeoffs.csv) · [Cost checks](results/cost-checks.csv) · [Summary](results/summary.json) |

Run the historical scoring from the repository root.

```sh
python3 -B benchmarks/evaluate.py --output-dir /tmp/codex-preset-analysis
python3 -B benchmarks/compare_routing.py --output /tmp/codex-v0.7.0-tradeoffs.csv
python3 -B benchmarks/compare_budget.py --output /tmp/codex-v0.7.0-budgets.csv
python3 -B benchmarks/compare_refresh.py > /tmp/codex-v0.7.0-refresh.csv
```

The 0.5.0 baseline checks source-cost reconstructions and reports Pareto frontiers and conditional preference intervals. The 0.7.0 scripts compare archived routes, feasible budget intervals and the refresh. See the archived guide for the exact interval formulas, cost assumptions and a check of the original 6.2 panel classifications. [v0.7.3 benchmark guide](https://github.com/CyberChun0329/codex-agent-presets/blob/v0.7.3/benchmarks/README.md)
