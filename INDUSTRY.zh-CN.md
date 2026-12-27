# 行业证据与任务选型

[English](INDUSTRY.md)

按具体交付物和决定验收的检查选型。同一个金融项目可能既要按规则对账，又要建可编辑工作簿、裁断争议。三类任务各有相应的证据和核验方法。[选型表](benchmarks/routing.csv)

## 什么时候参考行业比较

Artificial Analysis（AA）把多项评测加权为行业指数。先看指数的分项和权重，找到与任务最接近的评测，再核对推理强度、运行设置和得分单位。指数与所含分项共享证据。只有知识、材料与规则共同决定一项专业判断，且没有更贴合的任务规则时，才用综合专业判断分支。[AA 行业指数方法](https://artificialanalysis.ai/methodology/capability-indexes)

截至 2026 年 12 月 27 日，六个行业与 20 种模型强度组合形成的 120 个格子里，112 个有得分和费用。金融与会计、战略与运营、法律、工程、经济学各有 20 种，医疗健康有 12 种。八处缺测都在医疗健康，涉及 Terra 和 Astra 的 Low、Medium、High、Xhigh。Astra/Max 有医疗健康结果。[行业数据](benchmarks/v0.10.0/industry.csv) · [图表数据](benchmarks/v0.10.0/charts.json)

| 档位 | 六域公式初选 | 综合专业判断的最终采用 |
| --- | --- | --- |
| Balance | Sol/H | Sol/H。按 Balance 的费用权重，它在四个单独领域排名第一。战略与运营偏向 Sol/M，法律的 Terra/L 领先 Sol/H 0.21 个标准化效用分点。 |
| Quality | Sol/Max | Sol/X。六域得分均低于 Sol/Max，费用和估计耗时也更低。 |
| Extra Quality | Astra/Max | Astra/X。已测的五个领域中，得分、费用和估计耗时均低于 Astra/Max。医疗任务要求所选组合有医疗健康实测时，用 Astra/Max。 |

公式初选比较每个组合与各领域最优有价结果的最大差距，取差距最小的组合。复核时也考虑等待和费用，因此接受部分指数得分损失。缺测会限制对未测组合的判断，医疗健康尤其如此。[选型依据](EVIDENCE.zh-CN.md) · [初选与最终选择](benchmarks/v0.10.0/selection.csv)

## 各领域优先核对哪些证据

| 行业 | 工作及验收检查 |
| --- | --- |
| 金融与会计 | 按既定规则对账时，核对范围和例外。数字冲突时，说明单位、期间和计算，以便复算。可编辑工作簿要在原生应用中改输入、验重算。Vals EMB 上，Sol/Max 得 74.29 分，每题 0.84 美元、均时 14.8 分钟。Astra/H 得 77.11 分，每题 1.80 美元、均时 8.4 分钟。其他若干默认组合缺少同场结果。[Vals Excel 建模评测](https://www.vals.ai/benchmarks/emb-v1-1) |
| 战略与运营 | 既定流程由授权或状态决定成败时，核对权限范围、执行顺序和操作终态。AutomationBench 中，Sol/X、Astra/H 和 Astra/Max 的得分为 68.58、77.68 和 82.38，每题估计耗时为 140、146 和 280 秒。重试前先回读当前状态。[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) |
| 法律 | 判断资格时，把决定性事实对应到条款或例外。争点覆盖和记录保真都决定验收时，逐项回查实质主张的记录来源，再从应答事项反查遗漏。Harvey LAB-AA 中，Astra/Max 的严格通过率高于 Sol/Max，每题实质幻觉也更多。外部权威决定结论时另行核验。[Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · [Vals HLAB](https://www.vals.ai/benchmarks/hlab) |
| 医疗健康 | 按材料综合明示事实。重建有争议的时间线时，核对带日期的条目、来源版本和冲突。MLCR-AA 考查病历问答的完整性和准确性，HealthBench Professional 测量专业场景下的对话。核对结论所依赖的记录条目。[MLCR-AA](https://artificialanalysis.ai/evaluations/mlcr-aa) · [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) |
| 工程 | 迭代 CAD 设计时，修改一个驱动尺寸，在原生应用检查几何是否联动、约束是否成立。BenchCAD 2.1 Core 上，Sol/H、Sol/X 和 Sol/Max 的得分为 64.0、70.4 和 73.1。Extra Quality 对迭代几何沿用 Astra/X，本次数据缺少该组合的同场成绩。要求候选组合有 Core 实测时用 Sol/Max。[BenchCAD 2.1](https://benchcad.com/blog/benchcad-2-1) |
| 经济学 | 判断识别主张时回到研究和数据。验证已定估计方法时走科学计算。识别策略和观测量需要一起确定时走研究设计。行业指数汇集知识、推理与其他任务。估计或识别因果效应的专项比较证据仍待补充。[AA 经济学指数](https://artificialanalysis.ai/indexes/economics) |

预算明确时，在预算内比较对口评测的质量。验收有可量化的质量下限时，比较达标组合的费用。复核、延误和返工有数据时，一并纳入成本。[评测数据说明](benchmarks/README.zh-CN.md)
