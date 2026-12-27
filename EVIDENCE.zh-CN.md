# 评测证据与预设选型

[English](EVIDENCE.md)

0.10.0 的 Balance、Quality 和 Extra Quality 共用 38 条任务规则，包括上级默认和触发条件更具体的分支。先看要交付什么、哪项检查决定验收，再判断是否满足下一级条件。相互依赖的判断与核验由同一人负责。[选型表](benchmarks/routing.csv) · [评测数据说明](benchmarks/README.zh-CN.md)

数据冻结于 2026 年 12 月 27 日，涵盖 GPT-6 Luna、GPT-6.1 Terra、GPT-6.2 Sol 和 GPT-6.3 Astra，最多比较 20 种模型与推理强度组合。三档共采用 13 种默认组合。L、M、H、X 依次表示 Low、Medium、High、Xhigh，Max 为本次比较的最高强度。[观测表](benchmarks/v0.10.0/observations.csv)

## 从评测结果到默认组合

在同一项评测内，先把原始得分除以量表尺度，再扣除费用项。两种组合的费用项之差为 `k × log₂(费用比)`。费用翻倍时，Balance 需要多得 5 个标准化分点才划算，Quality 需要 2.5 个，Extra Quality 需要 1.25 个。比例、百分制、净分和 Elo 的尺度分别为 1、100、200、1000。

对每项评测或计价情景，计算各组合与同场最优有价结果的差距。原生 Codex 分项分别按普通输入价和缓存读取价估算，取两个情景中的最大差距。行业比较取六个领域中的最大差距。复算时固定各领域当前观测到的最佳效用。若缺测组合在已测领域的最大差距不超过最佳完整组合的最大差距，初选标为未决。新增数据可能改变参照值和赢家。[评测数据说明](benchmarks/README.zh-CN.md) · [离线复算](benchmarks/v0.10.0/replay.py)

38 条规则在三个档位共形成 114 个选择。其中 57 个有对应评测或可近似参考的专项评测，49 个采用初选，8 个经过复核调整。其余 57 个的证据较间接，沿用旧值。采用初选的 49 个选择中，有 29 个在本次费用权重、Elo 尺度和适用计价口径变动下保持稳定。这个统计反映对计分假设的敏感度，外推仍要看评测是否覆盖实际交付物。[任务与评测对应表](benchmarks/v0.10.0/tasks.csv) · [初选与最终选择](benchmarks/v0.10.0/selection.csv)

## 复核调整的八项选择

| 任务和档位 | 初选 → 最终采用 | 理由 |
| --- | --- | --- |
| 跨记录或多路径重建，Balance | Luna/Max → Sol/X，沿用旧值 | MLCR-AA 中，Luna/Max 的准确率为 88.89%，Sol/X 为 96.67%。重建冲突记录既要查全，也要准确对应原文。若只凭仓库代码即可解释，走仓库问答分支。 |
| 争点覆盖与记录保真，Balance | Sol/L → Sol/Max，沿用旧值 | Harvey LAB-AA 中，Sol/Max 严格通过率为 11.11%，Sol/L 为 3.06%。每题实质幻觉的平均次数分别为 0.050 和 0.092。 |
| 权限与状态决定成败的操作，Balance | Astra/Max → Sol/X | AutomationBench 的估计耗时从每题约 280 秒降为 140 秒。接受较低评测得分，以降低费用和等待时间。 |
| 结合知识、材料和规则的专业判断，Quality | Sol/Max → Sol/X | Sol/X 在六个领域都有实测。接受较低指数得分，以减少开支和等待。 |
| 权限与状态决定成败的操作，Quality | Astra/Max → Astra/H | Astra/H 和 Astra/Max 的得分为 77.68 和 82.38，估计耗时为 146 秒和 280 秒。每次仍须核验授权、操作顺序和终态。 |
| 结合知识、材料和规则的专业判断，Extra Quality | Astra/Max → Astra/X | 在有结果的五个领域，Astra/X 的估计费用和耗时更低。医疗任务必须有同领域实测时采用 Astra/Max。 |
| 争点覆盖与记录保真，Extra Quality | Astra/Max → Sol/Max | Harvey LAB-AA 中，Astra/Max 的严格通过率为 17.50%，高于 Sol/Max 的 11.11%。每题实质幻觉为 0.125 次和 0.050 次，费用约为 7.4 倍。覆盖优先且每项实质主张可在交付前独立核验时，可选 Astra/Max。 |
| 工期与预算充足的跨语言迁移，Extra Quality | Astra/Max → Sol/Max，沿用旧值 | Vals 迁移子集中，Astra/Max 多 4.26 分，费用为 7.33 倍，平均多约 22.5 分钟。Extra Quality 的费用权重增加 25% 后，初选会翻转。预算和工期允许时可考虑 Astra/Max。 |

按实际验收条件选择复核后的默认组合或适用的具体分支。[观测表](benchmarks/v0.10.0/observations.csv) · [行业实例](INDUSTRY.zh-CN.md) · [选型表](benchmarks/routing.csv)

## 写作与编辑

| 交付物 | Balance · Quality · Extra Quality | 证据 |
| --- | --- | --- |
| 保留原作者措辞和语气的审校、局部修改 | Terra/H · Terra/H · Terra/H | 沿用旧值，仍缺覆盖各档强度、检验原稿保真的同稿比较。交付前对照原稿核对改动。 |
| 材料与论点已定的起草或整体改写 | Sol/M · Sol/M · Astra/M | 在一篇技术稿的改写示例中，Sol/M 完成了 28 项指定清理检查中的 27 项，Astra/M 完成了 28 项。样本只有一篇，默认组合暂定。[同稿示例](https://flaviocopes.com/gpt-6-3-astra/) |
| 指定文风且叙事效果决定验收的创作 | Astra/M · Astra/M · Astra/M | ToneBench 主要测英文脚本。按 Elo 或按写作评分计算，Balance 的初选会变。[ToneBench](https://benchmark.towardsai.com/compare/family-openai.html) |
| 同时验收结构、引文和版式的起草或改写 | Quality 与 Extra Quality 可用 Astra/H | NewsLabs 数据中，Astra/H 完成 25 项任务中的 19 项，Astra/M 完成 14 项，估计每篇费用为 0.22 和 0.21 美元。缺少同场 Sol 结果。[NewsLabs](https://newslabs.io/leaderboard) |

中文写作评测没有标明推理强度，文风偏好和写作评分可作旁证。如果去掉唯一的同稿示例，就缺少直接确定整体改写所用强度的比较。交付时对照已确认材料核对事实、数字、引文、限定词和语气。[写作观测表](benchmarks/v0.10.0/writing.csv)

## 数据的适用范围

- **找与验收对应的分项。** 跨组件实现的 Quality 在原生仓库修改分项中选 Sol/X。按百分制，Sol/X 在 Codex 0.166.0 上得到 40.44 分，Astra/H 在 0.174.0 上得到 43.83 分。后者的估计费用是前者的 2.73 到 3.17 倍。综合榜把仓库问答、代码修改和终端任务合在一起，结果偏向 Astra/H。三类能力都决定验收时可考虑 Astra/H。分项得分包含必过检查和部分得分。[AA Codex 结果](https://artificialanalysis.ai/agents/coding-agents/codex) · [AA 编码评测方法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking)
- **核对费用和耗时口径。** 原生分项按公布的平均 token 用量和两种 API 输入计价估算，数据未提供分项耗时。其他来源的实测均时和估计耗时在表里分别标明。缓存写入、长上下文、复核和返工都可能影响总费用。硬时限和权限按实际任务检查。评测得分已经计入的失败、超时或违规只扣一次。[观测表](benchmarks/v0.10.0/observations.csv)
- **把每通过成本读作批次比值。** 按列明要点综合材料时，Balance 采用 Terra/M。GDP.pdf 的全通过率为 41.8%，按单次费用初选的 Luna/X 为 35.2%。每通过成本用单次费用除以观测到的全通过率，某一题重试的费用仍未测得。[GDP.pdf](https://artificialanalysis.ai/evaluations/gdp-pdf)
- **协作收益另行判断。** 计分样本测量特定模型与强度。具体任务的分片、并行或独立复核会带来多少收益，仍需观察。已就绪且可单独验收的工作可并行，最后由一位负责人验收合并后的交付物。
