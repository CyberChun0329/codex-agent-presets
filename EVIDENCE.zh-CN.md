# 评测依据与四档选型

[English](EVIDENCE.md)

四档预设为子代理提供 GPT-6 Luna、GPT-6.1 Terra、GPT-6.2 Sol 和 GPT-6.3 Astra，共 15 个模型与推理档位组合。M、H、X 分别为 Medium、High、Xhigh。[四档分工表](benchmarks/routing.csv)列出各项任务和条件对应的默认组合，[评测数据指南](benchmarks/README.zh-CN.md)说明数据口径和离线复算方法。

## 如何选型

先看交付物和决定验收的检查。追踪一条代码路径、修复跨组件故障、评审交互方案，各有不同的检查。相互依赖的步骤由同一负责人跟进，按剩余工作最接近的任务行选型。

在同时有得分和费用的组合中，Balance 衡量两种差距。一是得分与最高分的差距，二是费用与最低费用的对数距离。Economy 加重费用权重，Quality 和 Extra Quality 逐步加重质量权重。再检查缺测、端点敏感性、重大错误和耗时。证据不足时可保留原默认，同一组合也可以跨档使用。[公式与输入](benchmarks/README.zh-CN.md#选型方法) · [初选与复核结果](benchmarks/v0.8.0/reviewed.csv)

OpenAI 将 Luna 推荐给小型重复工作，也分别强调 Terra 的视觉和文字处理、Sol 的多步流程和仓库开发，以及 Astra 在高难度工程、界面和研究中的能力。四档对既定内容的文字修改均用 Terra/H，验收时核对原意和语气。Terra 和 Sol 都有官方写作依据，Briefcase 的呈现分尚未单测同文改写、事实保真和语气。[OpenAI 选型指南](https://developers.openai.com/api/docs/guides/model-selection) · [Terra 发布说明](https://openai.com/index/introducing-gpt-6-1-terra/) · [Sol 发布说明](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · [Astra 发布说明](https://openai.com/index/introducing-gpt-6-3-astra/)

## 0.8.0 的选型变化

| 任务与档位 | 比较与验收 |
| --- | --- |
| **终端主导的环境恢复**，Balance 和 Quality | Sol/H 改为 Astra/M。Codex Terminal-Bench 4.1 通过率从 53.54% 升至 63.13%，按输入全部未命中或全部命中缓存估算，单次费用分别降低 5.7% 和 1.4%。Extra Quality 改用 Astra/H，通过率 67.17%，较 6.2 Astra/X 的两种估价分别低 27.9% 和 35.9%。评测涵盖多类终端工作。仅在终端主导恢复时使用，修复后复跑原失败检查。[AA Codex 数据](https://artificialanalysis.ai/agents/coding-agents/codex) · [费用输入](benchmarks/v0.8.0/codex-costs.csv) |
| **跨组件集成**，Extra Quality | 6.2 Astra/X 改为 6.3 Astra/H。原生 FrontierCode-AA 评分为 43.48 和 43.83，Astra/H 两种估价分别低 27.5% 和 33.9%。Stirrup 的独立运行偏向旧组合，48.95 对 44.95。移除最高分端点会改变 Balance 和 Quality 的初选，两档分别保留 Sol/M 和 Sol/Max。[敏感性数据](benchmarks/v0.8.0/sensitivity.csv)由一名负责人跑通实际链路，协调修复后复验。[AA Codex 数据](https://artificialanalysis.ai/agents/coding-agents/codex) · [费用输入](benchmarks/v0.8.0/codex-costs.csv) |
| **仅靠仓库解释相互作用的路径**，Quality | Sol/Max 改为 Terra/Max。原生 SWE-Atlas-QnA-AA 通过率从 46.24% 升至 54.03%。全部输入未命中缓存时的估价高 19.8%，全部输入命中缓存时的估价低 1.2%。榜单未单列多路径子集。单路追因用 Terra/H，涉及冲突记录、运行日志或复现的重建仍用 Sol/Max。[AA Codex 数据](https://artificialanalysis.ai/agents/coding-agents/codex) · [费用输入](benchmarks/v0.8.0/codex-costs.csv) |
| **跨语言等价迁移**，Extra Quality | 行为等价是核心验收且工期允许时，用 Sol/Max。Vals Index 的 60 题迁移子集上，Sol/Max 得分 85.35%，每题 9.76 美元，均时 86.8 分钟。集成默认 6.3 Astra/H 对应 80.62%、16.07 美元和 51.4 分钟。工期不明、期限紧或等待会阻塞后续时用 Astra/H。该评测用 Pi，未提供旧 6.2 Astra/X 的同场结果。仍须跑通集成链路验证等价。[Vals Index](https://www.vals.ai/benchmarks/vals_index) · [观测表](benchmarks/v0.8.0/observations.csv) |
| **方法已定的科学计算**，Economy | Terra/H 改为 Sol/M。在 mini-swe-agent 的 Terminal-Bench-Science 中，通过率从 33.33% 升至 60.48%，每题从 0.62 升至 1.03 美元。整批费用除以通过次数约从 1.85 降至 1.70 美元，单题失败后的重试成本仍未知。交付时保留可复算输入并核对方法和不确定性。误差界或稳定性决定验收时，Balance 用 Sol/H，该榜未单列稳定性得分。[AA Terminal-Bench-Science](https://artificialanalysis.ai/evaluations/terminal-bench-science) · [观测表](benchmarks/v0.8.0/observations.csv) |

## 按实际验收判断

- **权限与状态。** 在 657 项 AutomationBench 模拟任务中，Sol/M 严格通过 272 项，每项 0.180 美元，Sol/H 通过 266 项，每项 0.209 美元。Sol/H 的违规事件共 237 起，Sol/M 为 261 起。Quality 在权限或状态顺序决定成败的既定流程中保留 Sol/H，验收时检查许可的顺序并回读终态。严格通过率已含违规判定，事件总数补充说明风险。[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa) · [行业案例](INDUSTRY.zh-CN.md)
- **只验最终答案的研究物理。** AA CritPt v2 允许离线运行代码，Astra/H 通过率 83.14%，每题约 0.31 美元，Astra/Max 对应 84.00% 和 0.86 美元。Quality 和 Extra Quality 在可比的只验答案任务中用 Astra/H。要求推导或证明时走论证分支，逐步复核。[CritPt v2](https://artificialanalysis.ai/evaluations/critpt-v2)
- **证明与反例。** 只有关键步骤明确时才用 High。关键推理或构造尚未解决，或暂时无法判断时，保留证明分支的默认强度。[Autoform-Hard 的记录](benchmarks/v0.8.0/observations.csv)只比较了两款模型的 Max 档，无法判断沿用已知论证需要多高的推理强度。
- **浏览器体验。** 原创交互方案要检查关键状态、操作与反馈。交付成品还要跑用户流程。浏览器三维体验本身决定软件验收时，四档均用 Sol/Max。已采集的 Arena 3D 结果中，Sol/Max 和 6.2 Astra/Max 的人类偏好分为 1869 和 1818。具体单场景同时验收保真度和操作手感时，Quality 和 Extra Quality 用 Astra/Max。AA-3D 的具体场景题偏向 6.2 Astra/Max，Elo 为 1318 对 1259，本代 Astra 的匹配场景数据仍缺。[Arena 3D](https://arena.ai/leaderboard/code/webdev/3d) · [AA-3D](https://artificialanalysis.ai/evaluations/aa-3d) · [历史前端数据](benchmarks/frontend.csv)

## 数字口径

2026 年 12 月的更新合并了近期结果与标明代际的历史观测。Codex 原生综合榜汇总三项评测的得分、费用和代理运行时间，选型时优先参考最贴近验收要求的分项。分项费用按公布的平均输入与输出 token 数和当时的 Standard 短上下文单价估算，分别将全部输入按普通输入价和缓存读取价计费。请求实际缓存、写入费用、长上下文价格、订阅额度、复核和返工都会影响总成本。

采集时原生榜未公布各分项的耗时。图表展示综合榜的平均代理运行时间，以及 Vals 提供的每题平均耗时。AA 用端点速度推估的时长在观测表中单独标明。均时只能描述对应运行，无法推断截止时间内的通过率或超时概率。Terra 的原生运行包含 Codex 0.163 和 0.166，Sol 与 6.2 Astra 用 0.166，6.3 Astra 用 0.174。模型分差反映各自运行设置。[AA 代理评测方法](https://artificialanalysis.ai/methodology/coding-agents-benchmarking) · [API 价目](https://developers.openai.com/api/docs/pricing#latest-models)

`floor` 行用同榜、同强度的上一代成绩作为质量参考，费用和耗时留空。例如 Harvey LAB-AA 中 Astra/H 行的 13.33% 属于 6.2。公式仅使用本代且有对应费用的成绩，其他组合保留未决。[观测字段](benchmarks/README.zh-CN.md#v080-数据表) · [行业证据](INDUSTRY.zh-CN.md) · [历史证据](https://github.com/CyberChun0329/codex-agent-presets/blob/v0.7.3/EVIDENCE.zh-CN.md)
