# Codex Agent Presets

**v0.11.0** · [English](README.md) · [安装](#安装) · [打开控制台](#打开控制台) · [更新和撤销](#更新和撤销) · [版本记录](CHANGELOG.md)

为本机或单个项目选择默认主模型和子代理分工。三档共用一棵决策树，按每个子任务的交付物和验收条件选择模型与推理强度。

## 安装

需要支持插件的 Codex、`codex` 命令和 Python 3.11 或以上版本。面板通过 `python3` 启动。Git 来源的更新还需要 Git。

在终端运行以下命令，注册仓库并安装插件。

```sh
codex plugin marketplace add CyberChun0329/codex-agent-presets
codex plugin add codex-agent-presets@codex-agent-presets
```

也可以从 [Releases](https://github.com/CyberChun0329/codex-agent-presets/releases) 下载 ZIP 和 SHA-256 校验文件。核验并解压到固定目录，进入包含 `.agents/plugins/marketplace.json` 的那一层，把第一条命令改为 `codex plugin marketplace add .`。本地市场会一直使用这个目录。

<details>
<summary>让 Codex 帮我安装</summary>

```text
请安装并启用 CyberChun0329/codex-agent-presets 的 Codex Agent Presets 插件。
如有我提供的 ZIP，请先核验并使用解压后的本地市场。未提供 ZIP 时，注册该 GitHub 仓库。
回读插件版本和启用状态，打开控制台让我选档。先不要应用预设或改动现有分工。
```

</details>

**安装或更新插件会保留已应用的分工。** 要启用新规则，请在相应范围重新应用档位。原来使用 Economy 的用户可改选现有三档之一，也可以让 Codex 撤销旧预设。

## 打开控制台

在桌面端进入 **插件 → Codex Agent Presets**，点击详情页右上角的 **打开插件**。旁边的「设置」管理插件本身。也可以在新会话里说「打开 Agent Presets 面板」。

1. 在卡片上方选择 **本机全局** 或 **指定项目**。项目模式需要选中受信任的目录。
2. 点卡片查看分工。想先核对开关、并发来源和目标文件时，点 **预览改动**。
3. 直接点目标卡片下方的 **应用**。Codex 可能要求批准写入，完成后面板会显示回读结果。

![三档控制台，卡片下方显示常规并发与配置上限](docs/images/console.zh-CN.png)

左上角显示全局文件中的预设。高亮卡片表示正在查看的档位，项目设置可覆盖全局设置。若安装后没有入口，请重启桌面端并检查插件是否已启用。直接打开 HTML 只能离线浏览。

## 选哪个档位

| 档位 | 偏好 | 默认主模型 | 建议推理强度 |
| --- | --- | --- | --- |
| [Balance](plugins/codex-agent-presets/profiles/balance.md) | 兼顾质量和成本 | GPT-6.2 Sol | High |
| [Quality](plugins/codex-agent-presets/profiles/quality.md) | 愿为更可靠的结果多付费 | GPT-6.3 Astra | High |
| [Extra Quality](plugins/codex-agent-presets/profiles/extra-quality.md) | 优先满足高难度验收要求 | GPT-6.3 Astra | Xhigh |

**应用**会设置默认主模型并启用子代理。已有的推理强度会保留，包括 Ultra。没有设置时由 Codex 选择。

<details>
<summary>按月订阅选择</summary>

以下仅作选档参考，实际用量取决于任务和[套餐限制](https://learn.chatgpt.com/docs/pricing)。

| 月订阅 | 建议 |
| --- | --- |
| Pro $500 | Quality 或 Extra Quality |
| Pro $200 | Balance 或 Quality |
| Pro $100 | Balance |
| Plus $20 | 避免日常工作一直使用 Ultra |

</details>

## 并发怎么生效

三档通常安排 **最多 9 个子代理同时工作**。如果有更多已就绪的独立任务，增派能缩短工期或补上重要缺口，主代理就可以直接增派。小任务可以完全不派。

未设置上限时，应用会把以下内容写入所选范围的 `config.toml`。旧版插件仍在管理的上限也会随之更新。

```toml
[agents]
enabled = true
max_concurrent_threads_per_session = 16
```

**16 是可同时打开的子线程数，不含主代理。** 使用第 10 到第 16 个名额无需手动改设置。执行过程中不会反复修改配置。空闲线程也可能占用名额，客户端或项目还可能有更低的限制。[Codex 子代理设置](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings)

已有自设和继承的上限会保留，包括旧键 `agents.max_threads`。例如原来设为 6，最多仍为 6 个子线程。设为 20 也会保留 20。若显式设置了优先级更高的 V2 会话总数，该总数包含主代理。点 **预览改动** 可查看应用前后的配置上限及来源。

面板核对的是磁盘文件。若上限只来自启动参数或当前启用的 Codex 配置档，请在会话中让 Codex 用 `--keep-limit` 应用预设。请在目标目录打开新会话，确认实际模型、角色和上限。若指引缺失，检查项目覆盖、`AGENTS.override.md` 和指引长度限制 `project_doc_max_bytes`。

## 子代理怎么协作

同一交付物指定一人做整体验收。例如，分片查证时，各人交回来源、缺口和冲突，由汇总者核对跨片遗漏。多个成品共用数字时，先统一数据来源，最后再核对成品是否一致。

**每项任务最多直接返修、复验一轮。** 主代理可提前把返修交给原负责人、把复验交给复核人，向双方说明检查项、允许修改的范围和可运行的高成本测试。双方只能请对方执行事先分配的步骤。同一文件的重叠改动或共享界面一次只交给一人。

1. 检查失败时，复核人通知主代理，并把出错版本和证据直接交给原负责人。
2. 原负责人将修订版和证据交回同一位复核人。其他独立工作继续推进。
3. 复核人汇报该版本的检查结果，主代理核对完整交付物并最终验收。

盲审使用新上下文，首次给出结论前保持隔离。需匿名或复验也要盲审时，由主代理协调。若对方无法继续、无法确认消息送达或复验失败，也交回主代理处理。

在 **角色分工** 页可查看流程。Codex 支持 `followup_task` 时，会用它向空闲的子代理续派任务。预设保留 Message Board 和自动唤醒的现有设置。

## 查看分工和依据

在 **决策树** 中搜索交付物。更细的验收条件不适用时，就用上一级的默认组合。**档位对照** 可只看差异，**角色分工** 介绍八个角色。

| 验收条件 | Balance | Quality | Extra Quality |
| --- | --- | --- | --- |
| 能逐项核对复制的值和键 | Luna/L | Luna/H | Luna/H |
| 局部校对并保留原意 | Terra/H | Terra/H | Terra/H |
| 在主张已定的前提下重写文稿 | Sol/M | Sol/M | Astra/M |
| 验证跨组件的完整流程 | Sol/X | Sol/X | Astra/H |
| 恢复终端环境并重跑原失败检查 | Astra/M | Astra/H | Astra/H |

Luna、Terra、Sol、Astra 分别指 GPT-6 Luna、GPT-6.1 Terra、GPT-6.2 Sol、GPT-6.3 Astra。L、M、H、X、Max 分别表示 Low、Medium、High、Xhigh、Max。

**选型依据** 展示成绩、美元费用和可用的耗时数据。绿点表示同图中没有其他组合能在分数和费用上同时做到一项更好、另一项不差。注意各图的计费单位，API 费用不能直接换算成套餐额度。

![跨语言迁移的评测对照](docs/images/benchmarks.zh-CN.png)

[完整分工表](benchmarks/routing.csv) · [选型方法](EVIDENCE.zh-CN.md) · [行业评测](INDUSTRY.zh-CN.md) · [数据和复算](benchmarks/README.zh-CN.md)

## 更新和撤销

- **检查更新** 只查版本。**更新插件** 会检查并安装可用版本。Git 市场需要匹配最新正式版的标签，本地市场需先把新版放入注册目录。更新后重新打开面板，按需再次应用档位。更新插件本身保留已应用的分工。
- **撤销** 时告诉 Codex「撤销这个插件对本机全局预设的修改」或指明项目路径。撤销会恢复插件首次管理该范围前的设置。需要还原时请先撤销，再卸载。若受管文件已被手动改过，请先核对差异。

<details>
<summary>配置文件在哪里</summary>

| 范围 | 分工指引 | 设置和角色 |
| --- | --- | --- |
| 本机全局 | `$CODEX_HOME/AGENTS.md` | `$CODEX_HOME/config.toml`、`$CODEX_HOME/agents/` |
| 指定项目 | `<项目>/AGENTS.md` | `<项目>/.codex/config.toml`、`<项目>/.codex/agents/` |

`CODEX_HOME` 默认为 `~/.codex`。插件只管理带标记的分工段、八个 `cqp_*.toml` 角色、根级 `model` 和上述子代理设置。撤销记录在 `$CODEX_HOME/.codex-agent-presets/`。写入意外中断时请保留该目录。

</details>
