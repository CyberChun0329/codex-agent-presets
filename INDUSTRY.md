# Industry evidence and task selection

[简体中文](INDUSTRY.zh-CN.md)

Choose a case by the deliverable and the check that determines acceptance. A finance project can involve fixed reconciliation, an editable workbook and a disputed judgment. Each calls for different evidence and checks. [Routing table](benchmarks/routing.csv)

## When the industry comparison applies

Artificial Analysis (AA) combines several evaluations into each industry index. Use the components and weights to find the evaluation closest to the assignment, then check effort, setup and scoring units. An index and its components share evidence. The broader professional-judgment case applies when no narrower case fits and knowledge, records and rules jointly determine a conclusion. [AA index methodology](https://artificialanalysis.ai/methodology/capability-indexes)

The December 27, 2026 snapshot has scores and costs for 112 of 120 combinations of industry and model–effort pair. Finance & Accounting, Strategy & Operations, Legal, Engineering and Economics have all 20 pairs. Healthcare & Medical has 12. Its eight missing pairs are Terra and Astra at Low, Medium, High and Xhigh. Astra/Max has a healthcare result. [Industry data](benchmarks/v0.10.0/industry.csv) · [Chart data](benchmarks/v0.10.0/charts.json)

| Preset | Initial across six domains | Adopted for professional judgment |
| --- | --- | --- |
| Balance | Sol/H | Sol/H. It leads in four individual domains at the Balance cost weight. Strategy & Operations favors Sol/M. In Legal, Terra/L is ahead of Sol/H by 0.21 normalized utility points. |
| Quality | Sol/Max | Sol/X. It has lower scores than Sol/Max across all six domains, with lower costs and estimated times. |
| Extra Quality | Astra/Max | Astra/X. It has lower scores, costs and estimated times than Astra/Max in the five measured domains. Use Astra/Max for a healthcare assignment that requires a pair with a healthcare result. |

The initial choices minimize the largest gap from the best priced result in each domain. The review accepts some loss in index score for less waiting and lower cost. Coverage gaps limit conclusions about unmeasured pairs, especially in healthcare. [Selection method](EVIDENCE.md) · [Initial and adopted choices](benchmarks/v0.10.0/selection.csv)

## Which evidence to use within a domain

| Industry | Task and acceptance check |
| --- | --- |
| Finance & Accounting | For a fixed reconciliation, verify coverage and exceptions against the specified rules. If figures conflict, record units, periods and the calculation so it can be reproduced. For an editable workbook, change inputs and verify recalculation in the native application. In Vals EMB, Sol/Max scored 74.29 at $0.84 and averaged 14.8 minutes per case. Astra/H scored 77.11 at $1.80 and averaged 8.4 minutes. Several preset defaults lack a matched result. [Vals Excel Modeling Benchmark](https://www.vals.ai/benchmarks/emb-v1-1) |
| Strategy & Operations | For an established workflow governed by authorization or state, verify the scope, sequence and final state. On AutomationBench, Sol/X, Astra/H and Astra/Max scored 68.58, 77.68 and 82.38, with estimated times of 140, 146 and 280 seconds per task. Confirm the current state before retrying. [AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) |
| Legal | For an eligibility decision, tie each decisive fact to a controlling provision or exception. If both issue coverage and fidelity to the record govern acceptance, compare the record behind each material claim and check for omitted issues. In Harvey LAB-AA, Astra/Max had a higher strict pass rate than Sol/Max and more material hallucinations per task. Verify external authorities separately when they determine the answer. [Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · [Vals HLAB](https://www.vals.ai/benchmarks/hlab) |
| Healthcare & Medical | Summarize the stated facts for document synthesis. Reconstruct a disputed timeline using dated entries, source versions and conflicts. MLCR-AA tests medical-record QA for completeness and accuracy. HealthBench Professional tests a different task, conversation in professional settings. Verify the entries on which the answer depends. [MLCR-AA](https://artificialanalysis.ai/evaluations/mlcr-aa) · [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) |
| Engineering | For iterative CAD, vary a driving dimension and check regenerated geometry and constraints in the native application. BenchCAD 2.1 Core scores Sol/H, Sol/X and Sol/Max at 64.0, 70.4 and 73.1. The Extra Quality Astra/X default for iterative geometry is carried forward without a matching Core result in this dataset. Use Sol/Max when required to choose a pair measured on Core. [BenchCAD 2.1](https://benchcad.com/blog/benchcad-2-1) |
| Economics | Assess identification claims against the underlying studies and data. Verify a settled estimator through scientific computing. Use research design when identification and observables must be chosen together. The industry index combines knowledge, reasoning and other skills. Dedicated comparative evidence for estimating or identifying causal effects remains open. [AA Economics Index](https://artificialanalysis.ai/indexes/economics) |

If a budget is specified, compare quality among matched runs within budget. If the acceptance test has a measurable quality floor, compare the cost of runs that reach it. Include review, delay and rework when those costs are known. [Benchmark guide](benchmarks/README.md)
