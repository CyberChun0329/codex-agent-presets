# 行业证据与任务选型

[English](INDUSTRY.md)

按决定验收的检查选型。同一个金融项目可能既要按表核对，又要建可编辑工作簿和判断争议事项。三者需要不同的证据和检查。相互依赖的判断交给同一负责人。

## 用行业指数找到对口评测

Artificial Analysis（AA）把独立测量的任务加权为六个行业指数。先看指数的子项和权重，再找与交付物最接近的评测，核对推理档位、运行设置与得分单位。综合指数与其中的子项共享证据。2026 年 12 月的数据中，金融与会计、战略与运营、法律、工程和经济学有 GPT-6.3 Astra 的成绩，医疗健康仍缺同代结果。[六项图表数据](benchmarks/v0.8.0/charts.json)展示实测组合，[观测表](benchmarks/v0.8.0/observations.csv)还保留标明代际的参考值。[AA 行业指数方法与权重](https://artificialanalysis.ai/methodology/capability-indexes)

| 行业 | 任务匹配与证据 |
| --- | --- |
| 金融与会计 | 对账规则完整时按固定步骤执行。数字冲突时说明单位、期间和例外，让他人能复算。情景联动的工作簿要改变输入并检查重算。Vals EMB 上，Sol/Max 得分 74.29%，每题 0.84 美元、均时 14.8 分钟，Astra/H 对应 77.11%、1.80 美元和 8.4 分钟。评测覆盖工作簿建模，多项默认档位仍缺同场结果。交付时验证实际工作簿中的依赖关系。[Vals Excel 建模评测](https://www.vals.ai/benchmarks/emb-v1-1) |
| 战略与运营 | 权限或状态顺序决定验收时，使用受约束的流程分支。AutomationBench 的 657 项任务中，Sol/H 的违规事件为 237 起，少于 Sol/M 的 261 起，严格通过率为 40.49% 和 41.40%。检查操作顺序并回读受影响的状态。反馈会改变可行路径时，走一般操作分支。[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) |
| 法律 | 应用既定规则时，把决定性事实对应到条款和例外。规则和事实相互作用，且争点覆盖与记录准确均决定验收时，使用相应条件分支。Harvey LAB-AA 检查交付物是否有偏离所给案卷的实质错误。外部权威决定结论时另行核验。[Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · [Vals HLAB](https://www.vals.ai/benchmarks/hlab) |
| 医疗健康 | 用材料综合整理明示事实。争议时间线或冲突记录要重建并引用决定性条目。MLCR-AA 同时考查病历问答的完整性和准确性。HealthBench 测量对话任务，普通场景与专业场景口径不同。按实际任务范围使用对应证据，并核对决定结论的记录。[MLCR-AA](https://artificialanalysis.ai/evaluations/mlcr-aa) · [HealthBench Professional](https://artificialanalysis.ai/evaluations/healthbench) |
| 工程 | 在实际运行环境验收软件。数值有效性决定验收时用科学计算分支。对于可编辑几何，改一个参数，在原生应用检查约束和联动对象。具备可比离线工具的只验答案研究物理题可用 CritPt 对应条件。[BenchCAD 2.1](https://benchcad.com/blog/benchcad-2-1) · [CritPt v2](https://artificialanalysis.ai/evaluations/critpt-v2) |
| 经济学 | 比较研究与识别主张用证据判断。验证已定估计方法用科学计算，选择识别策略与观测量用研究设计。AA 经济学指数加权知识、推理等多类任务。估计和因果识别的专项证据仍待补充。[AA 经济学指数](https://artificialanalysis.ai/indexes/economics) |

## 用验收条件选型

| 工作 | Economy | Balance | Quality | Extra Quality |
| --- | --- | --- | --- | --- |
| 规则与事实相互制约，争点覆盖和记录准确均须验收 | Sol/H | Sol/Max | Sol/Max | Astra/H |
| 修改输入后仍保持依赖关系的可编辑模型 | Terra/M | Sol/H | Sol/X | Astra/X |
| 迭代参数化几何并在原生工具中复验约束 | Terra/M | Sol/X | Sol/Max | Astra/X |

**资格裁定。** 过渡条款会改变适用要求，案卷里的日期会决定条款是否适用。核验日期和权威条款，并检查决定是否覆盖全部实质争点。Harvey LAB-AA 中，Sol/H 与 Sol/Max 的全通过率为 5.83% 和 11.11%，每题 1.03 和 1.92 美元。实质记录错误从每个已检查任务 0.025 起升至 0.050 起。Astra/Max 得分 17.50%，每题 14.24 美元，实质记录错误为 0.125 起。该面板缺 6.3 Astra/H。Vals HLAB 的独立设置中，Sol/Max 得分 12.08%，每题 2.25 美元，Astra/H 对应 7.50% 和 4.56 美元。两种口径的得分、费用和覆盖不同，继续按实际案件核对覆盖和事实保真。[Harvey LAB-AA](https://artificialanalysis.ai/evaluations/harvey-lab-aa) · [Vals HLAB](https://www.vals.ai/benchmarks/hlab) · [观测表](benchmarks/v0.8.0/observations.csv)

**CAD 装配。** 按既定尺寸和约束修改一族零件时，重新打开模型，改变一个驱动尺寸，检查相关零件是否正确联动。BenchCAD 2.1 Core 上，Sol/H、X、Max 的得分为 64.0、70.4、73.1，每题分别为 0.75、1.00、1.60 美元。Balance 对迭代几何用 Sol/X，局部修改能立即在原生应用检错时可用 Sol/H。选型数据缺本代 Astra 和 Terra 的同场成绩。[BenchCAD 2.1](https://benchcad.com/blog/benchcad-2-1) · [观测表](benchmarks/v0.8.0/observations.csv)

预算已给定时，在对口评测中比较预算内各组合的质量。质量要求可量化时，比较达到要求的组合费用。再检查失败后果，把有实测依据的复核、延误和返工纳入总成本。[选型方法](benchmarks/README.zh-CN.md#选型方法)用相对得分和执行费用提出常见任务的默认组合。
