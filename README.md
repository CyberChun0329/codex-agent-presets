# Codex Agent Presets

**v0.9.0** · [简体中文](README.zh-CN.md) · [Install](#install) · [Open the console](#open-the-console) · [Update and undo](#update-and-undo) · [Changelog](CHANGELOG.md)

Choose a primary model and delegate work in Codex with one plugin. Four presets use the same decision tree to select a subagent model and reasoning effort for each deliverable and its acceptance criteria. Set a default on this device or choose a preset for one project.

## Install

Use a Codex client with plugin support, the `codex` CLI and Python 3.11 or later. The panel runs `python3`. Git marketplace updates also require Git.

Register the repository and install the plugin from a terminal.

```sh
codex plugin marketplace add CyberChun0329/codex-agent-presets
codex plugin add codex-agent-presets@codex-agent-presets
```

For a local installation, download the ZIP and SHA-256 checksum from [Releases](https://github.com/CyberChun0329/codex-agent-presets/releases). Verify and unpack it into a permanent folder. From the directory containing `.agents/plugins/marketplace.json`, replace the first command with `codex plugin marketplace add .` and run the second command. Keep this folder in place for updates.

<details>
<summary>Ask Codex to install the plugin</summary>

```text
Install and enable Codex Agent Presets from CyberChun0329/codex-agent-presets.
If I supplied a ZIP, verify it and use the extracted local marketplace. Otherwise register the GitHub repository.
Check the installed version and enabled status, then open the console so I can choose a preset. Leave my current delegation settings unchanged.
```

</details>

**Installation leaves your settings in place.** If you use 0.7.3, its rules remain active until you apply a new preset. You can keep your existing roles, concurrency settings and `AGENTS.md`.

## Open the console

In the desktop app, go to **Plugins → Codex Agent Presets**. Click **Open plugin** at the top right, next to **Settings**. You can also ask Codex in a new chat to “Open the Agent Presets panel.”

1. Choose **Global** or **Project** above the cards. For a project, select a trusted directory.
2. Select a card to explore its rules. **Preview changes** optionally shows the subagent setting, the source of the concurrency limit and the files to be written.
3. Click **Apply** on the tier you want. Codex may ask you to approve the write. The panel checks the saved files and reports the result.

![Preset console with scope and preview controls above the cards, Apply on each card and the concurrency option below](docs/images/console.en.png)

The header shows the preset saved in the global file. The highlighted card is the tier you are viewing. A project can override the global preset. If the entry is missing after installation, restart the desktop app and check that the plugin is enabled. The standalone HTML file supports offline browsing only.

## Choose a tier

| Tier | Preference | Default primary model | Suggested effort | Default subagent limit |
| --- | --- | --- | --- | ---: |
| [Economy](plugins/codex-agent-presets/profiles/economy.md) | Lower usage | GPT-6.2 Sol | Medium | 3 |
| [Balance](plugins/codex-agent-presets/profiles/balance.md) | Quality for the cost | GPT-6.2 Sol | High | 6 |
| [Quality](plugins/codex-agent-presets/profiles/quality.md) | Higher quality | GPT-6.3 Astra | High | 8 |
| [Extra Quality](plugins/codex-agent-presets/profiles/extra-quality.md) | Pay more for difficult work | GPT-6.3 Astra | Xhigh | 8 |

**Apply sets the default primary model and preserves your reasoning effort.** If you use Ultra, applying Quality keeps Ultra. If effort is unset, Codex chooses its default.

<details>
<summary>Choosing by monthly subscription</summary>

Use these as starting points. Actual usage depends on the tasks and [plan limits](https://learn.chatgpt.com/docs/pricing).

| Monthly subscription | Recommendation |
| --- | --- |
| Pro $500 | Quality or Extra Quality |
| Pro $200 | Balance or Quality |
| Pro $100 | Economy or Balance |
| Plus $20 | Avoid using Ultra for routine work |

</details>

## Subagents and concurrency

**Apply** enables subagents in the selected scope's `config.toml`. A first application of Quality with no existing limit produces settings equivalent to the following.

```toml
[agents]
enabled = true
max_concurrent_threads_per_session = 8
```

- **No custom limit.** The plugin writes the tier default. Switching from Quality to Balance changes the limit from 8 to 6.
- **Custom or inherited limit.** The plugin preserves it by default, including the legacy `agents.max_threads` key. To use the tier value, select **Replace my concurrency limit with the tier default** below the cards before applying. The limit then follows future tier changes. Project changes stay in that project.
- **The primary does not count toward the limit.** Codex caps open subagent threads. Each tier also caps active subagents in its instructions. With a custom limit of four, Quality can open at most four. Tasks may use fewer. See the [Codex subagent settings](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings).

The panel checks saved files. Existing chats may pick up global instructions on the next turn and keep their current primary model. Verify the active model, roles and concurrency in a new chat in the target directory. If instructions are missing, check project overrides, `AGENTS.override.md` and the project instruction size limit `project_doc_max_bytes`.

## How agents work together

Work can start as soon as its inputs are ready. If a check fails, the primary can ask the original owners to continue. For example, one agent can reproduce a bug on the failing revision while another prepares a fix in a separate copy. Only one agent at a time controls a shared interface or makes overlapping changes.

Agents can share findings within their permissions. When a source changes, affected work is checked again. For example, a revised dataset may change both a chart and the conclusion drawn from it. One owner checks the combined result against the original request. The primary gives final approval. Blind reviewers receive only the agreed inputs and criteria.

## Explore routing and evidence

Search the **Decision tree** and expand an entry to see its acceptance criteria. If no narrower condition applies, use the parent default. **Compare** can show only the differences across tiers. **Roles** describes the eight assignments.

| Task | Economy | Balance | Quality | Extra Quality |
| --- | --- | --- | --- | --- |
| Copy data literally | Luna/M | Luna/H | Luna/H | Luna/H |
| Deliver a component against its interface contract | Terra/M | Terra/H | Terra/H | Terra/H |
| Verify a workflow across components | Terra/H | Sol/M | Sol/Max | Astra/H |
| Repair a terminal environment and rerun the failing check | Terra/H | Astra/M | Astra/M | Astra/H |

Luna, Terra, Sol and Astra refer to GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol and GPT-6.3 Astra. M, H and X stand for Medium, High and Xhigh.

**Benchmarks** compares scores, costs per task and measured average times where available. A green dot marks a result for which no other priced entry on the chart is at least as good on both score and cost and better on at least one. Dollar costs do not translate directly into subscription usage.

![Code migration scores, cost per task and average time](docs/images/benchmarks.en.png)

[All routes](benchmarks/routing.csv) · [Selection rationale](EVIDENCE.md) · [Industry benchmarks](INDUSTRY.md) · [Data and calculations](benchmarks/README.md)

## Update and undo

- **Check updates** only checks versions. **Update plugin** checks for and installs a newer version. A Git marketplace must match the latest stable release tag. For a local marketplace, first stage the new package in the registered directory. Reopen the panel after updating. Applied presets stay in place until you apply a tier again.
- **Undo** by asking Codex to “Undo the global changes made by Codex Agent Presets” or specifying the project path. Undo restores the settings from before the plugin first managed that scope. Undo before uninstalling if you want to restore them. Check any conflicting manual edits first.

<details>
<summary>Where settings live</summary>

| Scope | Instructions | Settings and roles |
| --- | --- | --- |
| Global | `$CODEX_HOME/AGENTS.md` | `$CODEX_HOME/config.toml` and `$CODEX_HOME/agents/` |
| Project | `<project>/AGENTS.md` | `<project>/.codex/config.toml` and `<project>/.codex/agents/` |

`CODEX_HOME` defaults to `~/.codex`. The plugin manages the marked instruction block, eight `cqp_*.toml` roles, root `model` and the subagent settings above. Undo records live in `$CODEX_HOME/.codex-agent-presets/`. Keep this directory if a write is interrupted.

</details>
