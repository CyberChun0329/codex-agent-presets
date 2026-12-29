# Changelog / 版本记录

## 0.11.0

### English

- Let the original owner and checker handle one repair and recheck directly with prior approval from the primary. See the flow in **Roles**.

### 简体中文

- 经主代理预先授权，原负责人和复核人可直接完成一轮返修和复验。流程见 **角色分工**。

## 0.10.0

### English

- Retire Economy and refine task routing and collaboration across the three remaining presets.
- Allow up to 9 active subagents in routine work and up to 16 on demand by default. Show limits and updated benchmarks in the console.

### 简体中文

- 取消 Economy，完善三档的任务分工和协作方式。
- 三档常规并发 9，默认可按需增派至 16。控制台显示并发设置并更新评测数据。

## 0.9.0

### English

- Improve multi-round collaboration with direct communication, parallel fixes and follow-up checks.

### 简体中文

- 完善子代理多轮协作，明确直接沟通、并行修复和复验的分工。

## 0.8.1

### English

- Use lower reasoning effort for proofs, derivations and counterexamples when the key steps are known.

### 简体中文

- 证明、推导和反例的关键步骤已知时，降低推理强度。

## 0.8.0

### English

- Open the new Codex plugin to compare and apply four presets, preview changes or update the plugin.
- Applying a preset enables subagents. Keep a custom concurrency limit or use the tier default.
- Add GPT-6.3 Astra, revise primary models and task routing, and compare benchmark scores, cost and time in the panel.

### 简体中文

- 新增 Codex 插件，支持四档对照、一键应用、可选预览和手动更新。
- 应用预设时开启子代理，可保留自设并发或改用档位上限。
- 引入 GPT-6.3 Astra，调整默认主模型和部分分工。面板可对比评测得分、费用和耗时。

## 0.7.3

### English

- Skip repeat model and effort checks on routine subagent follow-ups.

### 简体中文

- 子代理按原模型和推理档位续办时，省去重复核验。

## 0.7.2

### English

- Just a few small tweaks.

### 简体中文

- 就做了一点微小的工作

## 0.7.1

### English

- Shorten all four presets and refine task routing with defaults at every level.

### 简体中文

- 精简四档指引，细化任务分类，每一层都可直接选型。

## 0.7.0

### English

- Update the mathematical selection model, refine task routing, and adjust model and reasoning effort for some tasks.

### 简体中文

- 更新选型数学模型，完善任务分工，调整部分任务的模型与推理档位。

## 0.6.1

### English

- Use Sol/Medium for demanding code integration in Balance and for document Q&A about stated facts in Quality and Extra Quality.
- Add GPT-6.2 benchmark results and task costs. [Benchmark data](benchmarks/README.md)

### 简体中文

- Balance 的困难代码集成、Quality 和 Extra Quality 的文档事实问答改用 Sol/Medium。
- 补充 GPT-6.2 评测成绩与任务费用。[评测数据](benchmarks/README.zh-CN.md)

## 0.6.0

### English

- Streamline subagent routing with a shared decision tree and clearer assignments for source searches, document Q&A, code review and scientific validation.
- Add GPT-6.2 benchmark scores, per-task costs and a comparison of the four presets. [Benchmark data](benchmarks/README.md)

### 简体中文

- 四档采用统一决策树，精简子代理派发规则，细化来源查找、文档问答、代码审查和科学验证的分工。
- 补充 GPT-6.2 评测成绩、任务成本和四档对照。[评测数据](benchmarks/README.zh-CN.md)

## 0.5.2

### English

- Expanded subagent delegation for frontend work, visual evidence, rule interpretation, quantitative analysis, engineering diagnosis, terminal recovery, and deliverable checks.

### 简体中文

- 补齐前端开发、视觉证据分析、规则适用、定量分析、工程诊断、终端恢复和成品验收的子代理分工。

## 0.5.1

### English

- Initial support for GPT-6.2 Sol and GPT-6.2 Astra.
- Added benchmark scores and per-task costs by reasoning effort, with estimates labeled. [Benchmark data](benchmarks/README.md)

### 简体中文

- 初步支持 GPT-6.2 Sol 和 GPT-6.2 Astra。
- 补充了各推理档位的评测得分和每题费用，并标明费用估算值。[评测数据](benchmarks/README.zh-CN.md)

## 0.5.0

### English

- Rework all four profiles around task-specific quality and cost tradeoffs, with direct model and effort choices for distinct kinds of work.
- Explain the benchmark evidence, comparison method, source limits and profile preferences in [Benchmarks and preset design](EVIDENCE.md).
- Publish the aggregate data, cost inputs and offline [comparison script](benchmarks/README.md).

### 简体中文

- 按具体任务的质量与成本取舍调整四档配置，为不同工作直接选择模型和推理档位。
- 在[评测依据与预设设计](EVIDENCE.zh-CN.md)中说明评测、比较方法、来源局限及各档偏好。
- 公开汇总数据、费用输入和离线[比较程序](benchmarks/README.zh-CN.md)。

## 0.4.2

### English

- Choose child models for each task and reassess when the work changes.
- Simplify delegation and retry rules across all four profiles.

### 简体中文

- 按子任务选择模型，任务变化时重新判断。
- 简化四档的委派和重试规则。

## 0.4.1 — 2026-11-06

### English

- Prefer Terra for fixed-criteria document revision and review. Quality and Extra Quality normally start with Terra/High; Balance and Economy retain task-based effort selection.
- Added a local Terra/High vs Sol/High comparison for revision and review.

### 简体中文

- 四档固定标准的文稿修订和审阅优先 Terra：Quality、Extra Quality 通常从 Terra/High 开始，Balance、Economy 仍按任务选择推理档位。
- 补充 Terra/High 与 Sol/High 的本地修订、审阅对比。

## 0.4.0 — 2026-11-03

- Provide four independent English profiles and eight shared roles, with bilingual documentation and subscription-based recommendations.
- Install only the selected profile. Reinstalling or switching profiles replaces the same marked `AGENTS.md` block; other `config.toml` settings are preserved.
- Keep the three installation choices: scope, profile and optional daily repository update check.
- Limit child agents working at once to 3 for Economy, 6 for Balance, and 8 for Quality and Extra Quality.

- 提供四份独立的英文配置、八个共用角色及双语文档和订阅选档建议。
- 仅安装所选配置。重装或切换档位时替换 `AGENTS.md` 中同一个标记区块；保留 `config.toml` 的其他设置。
- 保留三个安装选项：作用域、档位和可选的每日仓库更新检查。
- Economy 最多同时使用 3 个子 agent，Balance 最多 6 个，Quality 和 Extra Quality 最多 8 个。
