# Codex Agent Presets

**v0.9.0** · [English](README.md) · [安装](#安装) · [打开控制台](#打开控制台) · [更新和撤销](#更新和撤销) · [版本记录](CHANGELOG.md)

用一个插件管理 Codex 的主模型和子代理分工。四档共用一棵决策树，按每项工作的交付物和验收条件选择模型与推理强度。可以给整台电脑设置默认档，也可以只为一个项目选档。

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

**安装本身不改分工。** 从 0.7.3 升级时，原预设会保留到你首次应用新档位。无需提前删除角色、重置并发或清空 `AGENTS.md`。

## 打开控制台

在桌面端进入 **插件 → Codex Agent Presets**，点击详情页右上角的 **打开插件**。旁边的「设置」管理插件本身。也可以在新会话里说「打开 Agent Presets 面板」。

![插件详情页右上角的“打开插件”按钮](docs/images/open-plugin.zh-CN.png)

1. 在卡片上方选择 **本机全局** 或 **指定项目**。项目模式需要选中受信任的目录。
2. 点卡片查看分工。想先核对开关、并发来源和目标文件时，点 **预览改动**。
3. 直接点目标卡片下方的 **应用**。Codex 可能要求批准写入，完成后面板会显示回读结果。

![四档控制台，右上方选择范围，卡片下方应用，右下角可替换自设并发](docs/images/console.zh-CN.png)

左上角显示全局文件中的预设。高亮卡片表示正在查看的档位，项目设置可覆盖全局设置。若安装后没有入口，请重启桌面端并检查插件是否已启用。直接打开 HTML 只能离线浏览。

## 选哪个档位

| 档位 | 偏好 | 默认主模型 | 建议推理强度 | 默认子代理并发上限 |
| --- | --- | --- | --- | ---: |
| [Economy](plugins/codex-agent-presets/profiles/economy.md) | 优先节省用量 | GPT-6.2 Sol | Medium | 3 |
| [Balance](plugins/codex-agent-presets/profiles/balance.md) | 平衡质量与费用 | GPT-6.2 Sol | High | 6 |
| [Quality](plugins/codex-agent-presets/profiles/quality.md) | 优先交付质量 | GPT-6.3 Astra | High | 8 |
| [Extra Quality](plugins/codex-agent-presets/profiles/extra-quality.md) | 愿为疑难工作付出更高成本 | GPT-6.3 Astra | Xhigh | 8 |

**应用会设置默认主模型，保留你选择的推理强度。** 例如原来用 Ultra，应用 Quality 后仍保留 Ultra。未指定强度时沿用 Codex 默认值。

<details>
<summary>按月订阅选择</summary>

以下仅作选档参考，实际用量取决于任务和[套餐限制](https://learn.chatgpt.com/docs/pricing)。

| 月订阅 | 建议 |
| --- | --- |
| Pro $500 | Quality 或 Extra Quality |
| Pro $200 | Balance 或 Quality |
| Pro $100 | Economy 或 Balance |
| Plus $20 | 避免日常工作一直使用 Ultra |

</details>

## 子代理开关和并发数

点 **应用** 时，插件会在所选范围的 `config.toml` 中启用子代理。以首次应用 Quality 且没有自设上限为例，相关设置等价于以下内容。

```toml
[agents]
enabled = true
max_concurrent_threads_per_session = 8
```

- **没有自设上限**时，插件写入档位默认值。以后从 Quality 切到 Balance，上限会从 8 改到 6。
- **已有或继承了上限**时，默认保留，包括旧键 `agents.max_threads`。要改用档位值，先勾选卡片下方的 **用档位上限替换自设并发**，再点应用。以后上限随档位调整。指定项目时只写该项目。
- **并发上限不含主代理**。Codex 限制同时打开的子代理线程，分工指引也限制同时工作的子代理数。自设上限 4 时，Quality 也只能同时开到 4 个。上限不保证每次都派满。[Codex 子代理设置](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings)

面板核对的是已保存的文件。已有会话可能在下一轮读取全局分工，主模型仍沿用当前选择。请在目标目录新开会话核对实际模型、角色和并发。若指引缺失，检查项目覆盖、`AGENTS.override.md` 和项目指引的总字节上限 `project_doc_max_bytes`。

## 子代理如何协作

一项工作所需的输入就绪后就可以开始。检查失败时，主代理可以请原负责人继续处理。例如，一个子代理在出错的版本上复现问题，另一个在独立副本里修复。要修改同一处内容或操作同一个界面时，同一时间只由一个代理负责。

代理可以在权限范围内交换发现。来源变化后，相关负责人会复核受影响的结果。例如，数据修订后，图表和据此得出的结论都可能需要更新。合并后由一个负责人对照原始要求检查整体结果，主代理最终验收。盲审者只接收约定的材料和审查标准。

## 查看分工和依据

在 **决策树** 中搜索任务，展开条目查看验收条件。找不到更具体的分支时，使用上一级的默认组合。**四档对照** 可只看差异，**角色分工** 说明八个角色各自负责什么。

| 工作 | Economy | Balance | Quality | Extra Quality |
| --- | --- | --- | --- | --- |
| 逐项复制数据 | Luna/M | Luna/H | Luna/H | Luna/H |
| 按接口契约交付组件 | Terra/M | Terra/H | Terra/H | Terra/H |
| 验证真实的跨组件流程 | Terra/H | Sol/M | Sol/Max | Astra/H |
| 在终端修复环境并复跑 | Terra/H | Astra/M | Astra/M | Astra/H |

Luna、Terra、Sol、Astra 分别指 GPT-6、6.1、6.2、6.3 对应模型。M、H、X 分别表示 Medium、High、Xhigh。

**评测对比** 按任务展示得分、每项费用和有实测数据的平均耗时。绿点表示同一张图中没有其他组合能在得分和费用两方面都不差、且至少一项更好。费用按美元计，无法直接换算为套餐额度。

![代码迁移评测中的质量、费用和平均耗时](docs/images/benchmarks.zh-CN.png)

[四档完整分工](benchmarks/routing.csv) · [选型依据](EVIDENCE.zh-CN.md) · [行业评测](INDUSTRY.zh-CN.md) · [数据与复算](benchmarks/README.zh-CN.md)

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
