# Codex Agent Presets

**v0.11.0** · [简体中文](README.zh-CN.md) · [Install](#install) · [Open the console](#open-the-console) · [Update and undo](#update-and-undo) · [Changelog](CHANGELOG.md)

Choose a primary model and a delegation preset for this device or one project. Each preset routes work by what the subagent must deliver and how the result will be checked.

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

**Installing or updating the plugin leaves applied presets in place.** To use the new rules, apply a tier in each scope you want to change. If you used Economy, choose one of the three current tiers or ask Codex to undo the old preset.

## Open the console

In the desktop app, go to **Plugins → Codex Agent Presets**. Click **Open plugin** at the top right, next to **Settings**. You can also ask Codex in a new chat to “Open the Agent Presets panel.”

1. Choose **Global** or **Project** above the cards. For a project, select a trusted directory.
2. Select a card to explore its rules. **Preview changes** optionally shows the subagent setting, the source of the concurrency limit and the files to be written.
3. Click **Apply** on the tier you want. Codex may ask you to approve the write. The panel checks the saved files and reports the result.

![Three presets with scope, Apply, preview and concurrency guidance](docs/images/console.en.png)

The header shows the preset saved in the global file. The highlighted card is the tier you are viewing. A project can override the global preset. If the entry is missing after installation, restart the desktop app and check that the plugin is enabled. The standalone HTML file supports offline browsing only.

## Choose a tier

| Preset | Preference | Default primary | Suggested effort |
| --- | --- | --- | --- |
| [Balance](plugins/codex-agent-presets/profiles/balance.md) | Balance quality and cost | GPT-6.2 Sol | High |
| [Quality](plugins/codex-agent-presets/profiles/quality.md) | Pay more for reliable results | GPT-6.3 Astra | High |
| [Extra Quality](plugins/codex-agent-presets/profiles/extra-quality.md) | Prioritize demanding acceptance criteria | GPT-6.3 Astra | Xhigh |

**Apply** sets the default primary model and enables subagents. It preserves your reasoning effort, including Ultra. If you have no preference set, Codex chooses the effort.

<details>
<summary>Choosing by monthly subscription</summary>

Use these as starting points. Actual usage depends on the tasks and [plan limits](https://learn.chatgpt.com/docs/pricing).

| Monthly subscription | Recommendation |
| --- | --- |
| Pro $500 | Quality or Extra Quality |
| Pro $200 | Balance or Quality |
| Pro $100 | Balance |
| Plus $20 | Avoid using Ultra for routine work |

</details>

## How concurrency works

All three presets normally keep **up to 9 subagents active**. When extra independent work can shorten the critical path or cover an important gap, the primary can start more as soon as they are ready. A small task may need none.

With no existing limit, Apply writes the following to the selected scope’s `config.toml`. It also updates a previous limit that the plugin still manages.

```toml
[agents]
enabled = true
max_concurrent_threads_per_session = 16
```

**16 is capacity for open child threads.** The primary can use slots 10–16 without asking you to change settings. It does not rewrite the limit mid-task. Idle threads can occupy slots. The client and project may impose lower limits. [Codex subagent settings](https://learn.chatgpt.com/docs/agent-configuration/subagents#global-settings)

Custom and inherited limits stay in place, including `agents.max_threads`. A custom 6 still limits the session to 6 children. A custom 20 stays at 20. Where an explicit V2 session total applies, that total includes the primary. **Preview changes** shows the saved limits before and after applying and their sources.

The console reads files. If a limit comes only from a launch option or an active Codex profile, ask Codex to apply the preset in chat with `--keep-limit`. To check the active model, roles and limit, start a new chat in the target directory. If instructions are missing, check project overrides, `AGENTS.override.md` and `project_doc_max_bytes`.

## How agents work together

One owner checks the combined result. For example, agents can check separate sets of records in parallel and report sources, gaps and conflicts. The owner reconciles them across sets. For linked deliverables, agree on shared figures first and check consistency at the end.

**One direct repair and recheck per assignment.** The primary can assign both steps in advance to the original owner and checker, specifying the check, permitted edits and costly tests. A peer can trigger only the step already assigned. Only one writer controls a shared file or interface at a time.

1. If the check fails, the checker alerts the primary and sends the owner the version and evidence.
2. The owner sends the revision and evidence back to the same checker. Independent work continues.
3. The checker reports the result for that revision. The primary verifies the complete deliverable and makes the final decision.

Blind reviewers start fresh and work in isolation through their first verdict. The primary coordinates anonymous reviews and blind rechecks. It also takes over if a peer cannot continue, delivery is uncertain or the recheck fails.

**Roles** shows this flow. Codex uses its native tools, including `followup_task` where available for idle peers. The preset leaves Message Board and automatic wake-up settings unchanged.

## Explore routing and evidence

Search the **Decision tree** for a deliverable. When the narrower check does not apply, use the parent default. **Compare** shows differences across tiers. **Roles** describes the eight assignments.

| Acceptance check | Balance | Quality | Extra Quality |
| --- | --- | --- | --- |
| Validate every copied value and key | Luna/L | Luna/H | Luna/H |
| Proofread locally without changing meaning | Terra/H | Terra/H | Terra/H |
| Rewrite a draft with settled claims | Sol/M | Sol/M | Astra/M |
| Verify a workflow across components | Sol/X | Sol/X | Astra/H |
| Recover a terminal environment and rerun the failed check | Astra/M | Astra/H | Astra/H |

Luna, Terra, Sol and Astra refer to GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol and GPT-6.3 Astra. L, M, H, X and Max mean Low, Medium, High, Xhigh and Max.

**Benchmarks** shows scores, USD costs and available time data. A green dot marks a result no other priced entry beats on one measure while matching or beating it on the other. Check the cost unit for each chart. API costs do not directly predict subscription usage.

![Benchmark comparison for a cross-language migration](docs/images/benchmarks.en.png)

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
