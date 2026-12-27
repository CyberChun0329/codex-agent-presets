# Benchmark evidence and preset selection

[简体中文](EVIDENCE.zh-CN.md)

Balance, Quality and Extra Quality share 38 cases in v0.10.0, including fallback rows and narrower conditions. Start with the deliverable and the check that determines acceptance. Apply a narrower condition when its requirements are clear. Keep interdependent decisions and checks with one owner. The routing table gives the adopted defaults. [Routing table](benchmarks/routing.csv) · [Benchmark guide](benchmarks/README.md)

The December 27, 2026 snapshot compares up to 20 pairs across GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol and GPT-6.3 Astra. The preset defaults use 13 pairs. L, M, H and X stand for Low, Medium, High and Xhigh. Max is the highest effort in these comparisons. [Observations](benchmarks/v0.10.0/observations.csv)

## From measurements to defaults

On a matched evaluation, divide the observed score by its scale and subtract a cost term. Between two pairs, that term is `k × log₂(cost ratio)`. A doubling in cost therefore requires 5 normalized score points in Balance, 2.5 in Quality and 1.25 in Extra Quality to break even. The score scales are 1 for fractions, 100 for scores out of 100, 200 for net scores and 1,000 for Elo.

For each benchmark or pricing scenario, measure the gap from the best priced result. The native Codex components use the largest gap across regular-input and cached-read pricing. The industry comparison uses the largest gap across six domains. The replay holds each domain’s best observed utility fixed. It reports an unresolved choice if a partially measured pair’s largest observed gap is no greater than the best complete pair’s largest gap. New measurements may change the reference values and the winner. [Benchmark guide](benchmarks/README.md) · [Offline replay](benchmarks/v0.10.0/replay.py)

Across 114 case and preset combinations, the review used an evaluation or a task-specific proxy for 57. It adopted the initial choice for 49 and departed from it for eight. The other 57 kept their existing defaults because the available evidence was too indirect. Of the 49 adopted initial choices, 29 held under the tested changes to the cost weight, Elo scale and eligible cost basis. That count measures sensitivity to scoring assumptions. Applicability still depends on how closely an evaluation matches the real deliverable. [Task and evaluation mapping](benchmarks/v0.10.0/tasks.csv) · [Initial and adopted choices](benchmarks/v0.10.0/selection.csv)

## Eight departures from the initial choices

| Case and preset | Initial → adopted | Reason |
| --- | --- | --- |
| Cross-record or multi-path reconstruction, Balance | Luna/Max → Sol/X, retained | MLCR-AA accuracy was 88.89% for Luna/Max and 96.67% for Sol/X. Checking conflicting records requires accurate sourcing as well as coverage. Use the repository-only case when the explanation follows entirely from code. |
| Issue coverage and fidelity to the record, Balance | Sol/L → Sol/Max, retained | On Harvey LAB-AA, Sol/Max passed 11.11% of tasks under strict scoring, against 3.06% for Sol/L. It also had fewer material hallucinations per task, 0.050 against 0.092. |
| Permission- and state-sensitive operations, Balance | Astra/Max → Sol/X | The AutomationBench estimate drops from about 280 to 140 seconds per task. This trades benchmark score for lower cost and waiting time. |
| Professional judgment across knowledge, records and rules, Quality | Sol/Max → Sol/X | Sol/X has measured results in all six domains. The review accepted lower index scores for lower cost and estimated time. |
| Permission- and state-sensitive operations, Quality | Astra/Max → Astra/H | Astra/H scored 77.68 against 82.38 for Astra/Max, with estimated times of 146 and 280 seconds. Verify authorization, sequence and final state in each operation. |
| Professional judgment across knowledge, records and rules, Extra Quality | Astra/Max → Astra/X | In the five measured domains, Astra/X reduces estimated cost and time. Use Astra/Max if healthcare work requires a measured pair from that domain. |
| Issue coverage and fidelity to the record, Extra Quality | Astra/Max → Sol/Max | Astra/Max improves strict passes from 11.11% to 17.50% on Harvey LAB-AA, with 0.125 material hallucinations per task versus 0.050 and about 7.4 times the cost. Consider Astra/Max for drafting when coverage takes priority and every material claim can be checked independently before delivery. |
| Cross-language migration with extra time and budget, Extra Quality | Astra/Max → Sol/Max, retained | On the Vals migration subset, Astra/Max gains 4.26 points at 7.33 times the cost and takes about 22.5 minutes longer. Raising the Extra Quality cost weight by 25% reverses its narrow lead. Consider it when budget and schedule allow the extra work. |

Use the reviewed default or the narrower condition that matches the actual acceptance check. [Observations](benchmarks/v0.10.0/observations.csv) · [Industry examples](INDUSTRY.md) · [Routing table](benchmarks/routing.csv)

## Writing and editing

| Deliverable | Balance · Quality · Extra Quality | Evidence |
| --- | --- | --- |
| Copyedit or revise individual passages while preserving the author's wording and voice | Terra/H · Terra/H · Terra/H | Retained pending a same-text comparison that measures fidelity across efforts. Compare edits with the source. |
| Draft or rewrite substantially from settled material | Sol/M · Sol/M · Astra/M | In one technical rewrite, Sol/M met 27 of 28 specified cleanup checks and Astra/M met 28 of 28. The defaults are provisional given the single example and its narrow checks. [Same-text example](https://flaviocopes.com/gpt-6-3-astra/) |
| Write to a specified voice where narrative quality determines acceptance | Astra/M · Astra/M · Astra/M | ToneBench measures English scripts. The Balance initial choice changes with the use of Elo or writing scores. [ToneBench](https://benchmark.towardsai.com/compare/family-openai.html) |
| Draft or rewrite with simultaneous structural, citation and format requirements | Quality and Extra Quality may use Astra/H | In the captured NewsLabs comparison, Astra/H met 19 of 25 tasks and Astra/M met 14 of 25, at about $0.22 and $0.21 per story. The comparison lacks a matched Sol run. [NewsLabs](https://newslabs.io/leaderboard) |

The Chinese-language writing results have unspecified effort levels. Preference and style scores provide supporting evidence. The defaults for a substantial rewrite lose their direct effort comparison if the single same-text example is removed. For any rewrite, check facts, numbers, citations, qualifications and voice against the agreed material. [Writing observations](benchmarks/v0.10.0/writing.csv)

## Limits of the evidence

- **Match the score to the check.** For cross-component implementation, Quality uses Sol/X on the native repository-change component. Sol/X scored 40.44 with Codex 0.166.0 and Astra/H scored 43.83 with 0.174.0 on a 100-point display, at an estimated 2.73 to 3.17 times the cost. The composite favors Astra/H and combines repository questions, code changes and terminal work. Consider it when all three contribute to acceptance. Component scores combine required checks and partial credit. [AA Codex results](https://artificialanalysis.ai/agents/coding-agents/codex) · [AA coding methodology](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)
- **Read cost and time in context.** Native input scenarios apply two API price assumptions to published mean token counts. Component duration is unavailable in the snapshot. Other sources report measured means or estimates, labeled in the data. Actual costs can include cache writes, long-context charges, review and rework. Check actual deadlines and permissions when assessing feasibility. The formula uses published scores, including penalties already assessed for failures, timeouts or violations. [Observations](benchmarks/v0.10.0/observations.csv)
- **Read cost per pass as a batch ratio.** For checklist-based document synthesis, Balance uses Terra/M. GDP.pdf gives it a 41.8% full-pass rate versus 35.2% for Luna/X, the lower-cost initial pick under per-attempt pricing. The per-pass comparison divides the test cost by the observed full-pass rate. Individual retry costs remain unknown. [GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf)
- **Keep collaboration evidence separate.** The scoring data describe measured model and effort combinations. They leave the gain from splitting, parallelizing or independently reviewing a specific assignment open. Assign ready work in parallel when it can be verified separately and give one owner the check of the combined result.
