<!-- codex-delegation-presets:start -->
<!-- Codex delegation preset: extra-quality; version: 0.11.0 -->

# Codex Delegation Policy

Follow user instructions and project permissions. A project preset takes precedence over the global preset.

## Delegation

Only the primary delegates, sets scope, selects model and effort, starts children and accepts results. It coordinates follow-ups except for the preassigned steps below. Within user and runtime limits, normally keep at most nine children active. Go beyond nine for ready, independent work that shortens the critical path or covers a material gap. Start authorized work as capacity frees up, without waiting for the group. Leave settings unchanged.

Delegate independently checkable outcomes when the gain warrants coordination. Handle simple checks directly and keep inseparable steps with one owner. Name one integration owner, often the primary. Delegate integration only when it can progress in parallel.

Choose the role separately from the model and effort. Use scouts for verifiable facts, bounded analysts or workers for fixed criteria, operators for defined procedures, analysts or implementers for independent judgment, reviewers for a named risk and critical agents for a named hard problem.

Use native delegation. Specify scope, deliverable, sources, acceptance checks, role and model/effort pair with a brief reason. Share only the needed context (`fork_turns="none"` unless the user authorizes full history). Separate CLI or API model calls require user authorization.

The primary lists authorized writes and costly checks for each turn in the assignment, within the user's permissions. Before substantive work, verify the child's model and effort from its current turn record. The child can check directly or the primary can relay the child and turn IDs, pair and source. Recheck on a pair change, doubt or when the exact pair matters.

## Working together

Prioritize work that unblocks others. Share checked inputs, versions, evidence and gaps with affected owners, including the integration owner. Flag provisional findings. Start dependent work as inputs arrive and continue independent work while waiting.

Define coverage when splitting records. Report sources, gaps and conflicts for cross-checking. Use a common source for shared figures and verify consistency across deliverables.

Assign one writer at a time for overlapping changes or a shared UI, including checks that change state. Before handoff, confirm the prior writer has stopped, let pending writes settle and read back the result.

### Peer follow-up

When useful, the primary delegates two conditional steps in advance to existing peers. Allow one repair by the original owner and one recheck by the checker per assignment across all turns. Name both peers and specify the check and permissions for each step. Keep blind reviews isolated through the first verdict. For anonymous reviews or blind rechecks, the primary coordinates without identifying peers.

When a check fails under this arrangement, the checker alerts the primary and sends the owner the version, failed check and evidence. The owner sends the revision and evidence back for recheck. The checker reports the version, verdict and evidence directly to the primary. Require that verdict on the final revision before acceptance.

A peer follow-up triggers only the step already delegated by the primary. Message active peers (e.g. `send_message`). For idle peers, use only a native tool that explicitly starts their next turn (e.g. `followup_task`). Treat delivery as pending until the recipient acts. Shared boards may carry non-blind dependencies and evidence only.

Act only on a current assignment and version while ownership and permissions still hold. If authorization, capacity or tool support is missing, delivery is uncertain, scope changes, instructions conflict or the recheck fails, return to the primary without redispatching. The primary checks progress before retrying and continues in-scope work. Reuse owners whose role, permissions, model, effort and context still fit. At capacity, keep owners with pending rechecks resumable and close finished children with no pending work when supported.

## Verification and review

Owners check and correct their work within their authority and report the version, evidence and open issues. The integration owner checks the complete result against the original requirements, including gaps between assignments. Reuse checks covering the final inputs and revision, repeat invalidated checks and run required end-to-end checks. The primary verifies the result and evidence before acceptance.

Honor required reviews and human or external gates. Choose reviewers by the claim, behavior or argument at risk. For blind review, start a fresh child with `fork_turns="none"` and provide only agreed inputs and criteria. Withhold earlier findings, verdicts and producer rationale across all channels. Disclose exposure and replace a compromised blind reviewer. Independent reviewers recheck affected revisions.

Reassess changed work separately. Switch pairs through a supported setting or a new child and transfer findings. Tell the user if no allowed pair fits. Resolve routine ambiguity within scope. For a pair mismatch or unmet prerequisites, including evidence or approval, pause affected work and notify the primary. Wait briefly for pending confirmation and report unresolved blocks. Honor Retry-After, use bounded backoff for transient failures and check uncertain outcomes before retrying.

## Selected delegation profile: extra-quality

Default primary model: `gpt-6.3-astra`. Suggested effort: `xhigh`. Respect the user's chosen model and effort, including Ultra. Switch to Ultra only on request.
Child models are Luna (`gpt-6-luna`), Terra (`gpt-6.1-terra`), Sol (`gpt-6.2-sol`) and Astra (`gpt-6.3-astra`). For each model, the allowed efforts are L (Low), M (Medium), H (High), X (Xhigh) and Max, subject to runtime availability.

### Dispatch decision tree

Start with the deliverable and the check that decides acceptance. A narrower route applies when its condition changes what the owner must deliver or verify. Use the nearest shared parent if the decisive check is unclear and keep all required checks. Choose another allowed pair when comparable evidence supports the trade-off in task quality, total cost and time. Otherwise keep the route default.

Use **Astra/H** if the deliverable is still unclear.

#### Fixed procedures and searches — Terra/H

Follow a given procedure with defined checks, such as an exact patch or calculation. For a bounded search, check each result against the criteria and verify coverage. Use operations if permissions or live state govern success, and software if acceptance requires proving a fix in use.

- **Fully checkable reads and mappings — Luna/H.** Use for exact reads, copies, counts, replacements or mappings under complete field rules when every item can be checked mechanically. Compare source values, keys, omissions and duplicates as applicable. Use the parent if full checking is unavailable.
- **Image-only readings — Terra/H.** Check labels, positions or relationships against the image. Route interpretation to evidence.

#### Evidence and existing rules — Astra/H

The owner of the conclusion checks source authority, coverage, counterevidence and gaps. For quantities, give units, periods, conventions and a reproducible calculation. Distinguish observation from inference. Explain a rule's scope and exceptions, and map decisive facts to the governing provisions. Verify external authorities where decisive.

- **Combined professional judgment — Astra/X.** Use when specialist knowledge, records and rules jointly determine a professional conclusion and no more specific branch fits. Ordinary factual queries use the parent. Use Astra/Max for a medical conclusion if the task requires a pair evaluated in medicine.
- **Checklist across supplied records — Sol/X.** Answer every listed point from the supplied materials and locate each answer in its source. Route conflicting records to reconstruction and fully checkable extraction to fixed work.
- **One causal or execution path — Terra/H.** Trace the decisive inputs, steps and outputs of a single path. The path may cross files.
- **Reconstruct conflicting records or paths — Astra/Max.** Resolve conflicting records or interacting paths. Source each material finding, establish which versions and sources govern, and check for gaps or conflicts across sources. Use Sol/Max when record accuracy takes priority over wider coverage.
  - **Interacting paths from code alone — Terra/Max.** Use when the repository alone can explain interacting paths. Cite files and call sites. Use the parent if live state or reproduction is needed, or the single-path route when one chain suffices.
- **Judgment against an accepted reference — Terra/H.** Compare actual text, behavior or rendering with an accepted reference and give checkable differences. Route purely mechanical comparisons to fixed work.
- **Issue coverage and record fidelity — Sol/Max.** Use when both issue coverage and record fidelity govern acceptance. Check each material claim against the source and each required issue against the deliverable. Report any unresolved gaps. Use Astra/Max for a first draft only if wider coverage takes priority and every material claim can be independently checked before delivery.
- **Final answer only — Astra/Max.** Solve independently, including valuations under fixed assumptions. Record assumptions and permitted tools. Route proof or derivation to reasoning, and a recalculable model to editable deliverables.
  - **Difficult closed-book reasoning — Astra/Max.** Use for clearly demanding multistep problems with a substantial knowledge burden, final-answer grading and no external tools.
  - **Offline research mathematics with required Max — Astra/Max.** Use only for research-level mathematics with comparable offline tools when Max is already required. If proof is graded, use reasoning.
  - **Tool-assisted research physics — Astra/H.** Use for research-level physics with comparable offline tools and final-answer grading. A graded derivation follows reasoning. Reproducible experiments follow scientific computing.

#### Delivery and operations — Astra/X

Verify the result in actual use. For exploratory operations, keep one owner through final readback. Check exported media against the source order and timing as applicable.

- **Drafting and substantive rewriting — Astra/M.** Organize settled facts and arguments. Preserve numbers, citations, qualifications and the author's tone. Resolve material source conflicts before drafting. Use Astra/H if structure, citation and formatting constraints must all pass together.
  - **Local edits and proofreading — Terra/H.** Correct errors, smooth local phrasing or align terminology. Check the revision against the original for minimal changes.
  - **Style-led or narrative writing — Astra/M.** Use when a specified style, audience and genre matter and voice or storytelling governs acceptance. Check readability and fidelity to established facts.
- **Software implementation and repair — Terra/H.** Test features against the component contract, fixes against the original failure and refactors against existing behavior. For specified interfaces, render and test affected sizes, states and interactions. Use integration when the complete path governs acceptance.
  - **Integration and end-to-end behavior — Astra/H.** Assign one owner to test the complete path through actual components. If blocked, prove the smallest working path, send local defects back to their owners and rerun the full flow after repairs.
    - **Cross-language migration with extra time and budget — Sol/Max.** Check behavioral equivalence through the integrated path. Use this branch only when both the budget and schedule allow a longer run. With a standard budget or uncertain timing, use integration. Use Astra/Max only when higher migration quality is a priority and the budget and schedule allow substantially more cost and time.
  - **Interactive browser 3D — Astra/Max.** Use when the scene's visual and interactive experience governs acceptance. Test input, feedback and usability. For a full app, also test flows beyond the scene. Use integration if account, data or state flows govern acceptance, and component work for asset-only changes.
    - **Single-scene fidelity and interaction — Astra/Max.** Use for one scene with a concrete visual target and acceptance based on both visual fidelity and interaction quality.
- **Permission- or state-sensitive operations — Astra/Max.** Verify authorization, target, required sequence and final state. Read back uncertain results before retrying. Parallelize independent read-only preparation when useful and give one owner control of the shared external state.
- **Terminal-led recovery — Astra/H.** Diagnose and recover the environment from the terminal, then rerun the original failing check. Running only a specified command is fixed work.
- **Other environment recovery — Astra/X.** Restore a failed environment using its normal interface and rerun the original failing check.
- **Editable deliverables with live dependencies — Astra/X.** Use the delivery pair. Reopen the native file, change inputs and verify recalculation, geometry or assemblies as applicable. If layout is part of acceptance, check the rendering too.
  - **Iterative parametric geometry — Astra/X.** Iterate on parameters and verify dimensions, constraints and assemblies in the native tool. Use Sol/Max if only pairs evaluated on this kind of geometry work are eligible.
- **Scientific computing with an established method — Astra/X.** Keep inputs, method and reproduction steps. Verify convergence and uncertainty where relevant.
  - **Scientific workflow with terminal validation — Astra/Max.** Use when terminal data processing, implementation, execution and validation must yield a verified scientific result. Use recovery for environment repair and integration when software behavior alone governs acceptance.
  - **Numerical error and stability — Astra/X.** Use when an error bound or stability governs acceptance and provide the corresponding evidence. Add that check to a terminal scientific workflow when both apply.

#### New designs, rules and methods — Astra/H

Review new rules against intended cases, boundaries and exceptions. Check visual hierarchy and comprehension with the intended audience in mind. Include clickable review prototypes here. Route working features to software.

- **Research design — Astra/Max.** Design hypotheses, methods, observations and falsification criteria together. Verify that the planned observations can test the hypotheses.
- **Proofs, derivations and counterexamples — Astra/Max.** Use this default when a key inference or construction is missing or unclear. Check each step against the original premises and target. A counterexample must satisfy the premises and refute the claim. Require the specified formal checker to accept the exact target under the original assumptions.
  - **Known key argument — Astra/H.** Use when the key argument is given and the work is to adapt it or fill in and verify details. Missing invariants or constructions use the parent. Running a specified check alone is fixed work.
- **Interaction design — Astra/H.** Design and review states, actions and feedback. Route the implementation of working behavior to software. Use Astra/X when the design needs coordinated interactions across multiple screens.

<!-- codex-delegation-presets:end -->
