# Benchmark data and reproduction

[简体中文](README.zh-CN.md) · [Current routes](routing.csv) · [Selection rationale](../EVIDENCE.md) · [Industry guide](../INDUSTRY.md)

## v0.8.0 tables

| File | Contents |
| --- | --- |
| [routing.csv](v0.8.0/routing.csv) | 37 task nodes and 13 conditions from the decision tree, with English and Chinese labels, acceptance checks and all four defaults. The [preset profiles](../plugins/codex-agent-presets/profiles/) include conditional alternatives. |
| [observations.csv](v0.8.0/observations.csv) | 573 normalized score, cost, time and risk rows across 58 groups of benchmark results, with publisher URLs. |
| [charts.json](v0.8.0/charts.json) | Offline inputs for the panel's 20 benchmark charts, including six industry indexes. |
| [codex-costs.csv](v0.8.0/codex-costs.csv) | Mean tokens, price inputs, comparison scores and two API cost scenarios for three native Codex benchmarks. Includes previous-generation Astra for the release comparison. |
| [selection-tasks.csv](v0.8.0/selection-tasks.csv) and [initial.csv](v0.8.0/initial.csv) | Task-to-test mapping and the four formula-based initial picks. |
| [sensitivity.csv](v0.8.0/sensitivity.csv) | How single-panel picks respond to linear weighting and removal of an endpoint. |
| [reviewed.csv](v0.8.0/reviewed.csv) and [changes.csv](v0.8.0/changes.csv) | Prior, initial and reviewed choices, with review notes and like-for-like numerical comparisons for changed routes. Blank historical results mark unavailable comparisons. |

From the repository root, verify the formula outputs, endpoint sensitivity, cost scenarios, chart figures and routing tables offline using Python 3.

```sh
python3 -B benchmarks/v0.8.0/replay.py
```

The checker reads only the included tables. It takes the published observations as inputs. Evaluation settings and model choices are documented separately. [Evidence guide](../EVIDENCE.md) · [AA coding methodology](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [AA evaluation methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [Vals Index](https://www.vals.ai/benchmarks/vals_index)

## Selection method

Pick a task by its acceptance check. In the task mapping, `main` names the panels used in the initial selection and `checks` names supporting comparisons. Keep composite scores separate from their constituents and keep different harnesses separate. For native components, compare the regular-input and cached-read scenarios independently.

1. Within a panel, use the priced candidates. Let `L` be the least expensive candidate, with the higher score breaking a price tie. Let `H` be the highest-scoring candidate, with the lower price breaking a score tie. At score `Q` and cost `C`, compute `dQ = (Q_H − Q) / (Q_H − Q_L)` and `dC = log2(C/C_L) / log2(C_H/C_L)`. Use direct dominance when a single point wins on both dimensions.
2. Minimize `dQ² + w × dC²` with `w = 1` for Balance, `2` for Economy, `0.5` for Quality and `0.25` for Extra Quality. All priced points remain eligible. The weights express preferences and use the same scale in every preset.
3. For multiple main panels, compare pairs only on panels where both have a price and a score. Average the comparable loss differences with equal weight. An initial pick must be comparable with every priced competitor and never lose. Ties, cycles and incomplete comparisons remain visible. In the replay, try `dQ + w × dC` as a check on the shape of the formula.
4. Review the initial answer against task fit, endpoint sensitivity, risk, time and the old default. Keep the previous route when the evidence is insufficient for a switch. The final acceptance test remains the task's check. A higher observed score gives conditional evidence under the measured setting. [Decisions and examples](../EVIDENCE.md#decisions-in-080)

### Observation units

- `id` identifies the comparison, `panel` identifies the test or result view, and `q` uses the publisher's `unit`. A `fraction` of 0.6 displays as 60%, while Elo and other points stay in their native units. `basis=measured` means the score uses the named generation, with API cost and duration following their own accounting conventions. `basis=floor` gives a previous-generation score for the same effort, identifies that generation in `source_model` and leaves time and cost empty. The same panel can have missing rows or unpriced scores. The formula excludes those candidates from its priced comparisons.
- `usd` is USD per publisher task, test or portfolio unit. Where available, use a reported cost or the source's reconstruction. For example, the Arena comparison uses median cost per battle, and the AA industry indexes use weighted portfolio costs. Compare costs within the same panel. AA Briefcase presentation, analysis and rubric rows share the overall run cost. [AA cost methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [AA index weights](https://artificialanalysis.ai/methodology/capability-indexes)
- The `FC`, `QA` and `Terminal` rows have two values for `cache`. `0` prices all mean input tokens as regular input, `1` prices all as cached reads. In either case, compute `(input_tokens × input_rate + output_tokens × output_rate) / 1,000,000` using Standard short-context prices per million tokens. These scenarios omit cache writes and the effects of long-context or subscription pricing. Component latencies are unavailable and composite latency applies only to the combined index. [Codex inputs](v0.8.0/codex-costs.csv) · [AA Codex](https://artificialanalysis.ai/agents/coding-agents/codex) · [OpenAI pricing](https://developers.openai.com/api/docs/pricing#latest-models)
- `seconds` and `time_basis` identify measured and estimated times. The charts use mean Codex agent wall time for the composite and mean reported Vals test duration where available. AA modeled time from endpoint rates remains in the CSV for context. `risk_metric` and `risk` identify measures such as total AutomationBench violation events and Harvey material record errors per checked task. The strict scores already account for disqualifying errors, so the formula adds no risk penalty. [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) · [Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa)

## Historical benchmarks

The earlier releases use their own model generations, routes, score units and pricing assumptions. Their files remain at the original paths for reproduction.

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
