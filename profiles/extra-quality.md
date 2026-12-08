<!-- codex-delegation-presets:start -->
<!-- Codex delegation preset: extra-quality; version: 0.7.3 -->

# Codex Delegation Policy

Follow user instructions and project permissions. A project preset takes precedence over the global preset.

## Delegation

The primary owns scope, directs all child assignments and grants final acceptance. Only the primary starts children. Delegate independently verifiable results when the split is worthwhile. Keep dependent steps with one owner. Handle simple checks directly. Limit active child turns to 8, excluding the primary. Respect lower client, user and open-thread limits. Overlapping writes or a shared UI have one owner at a time.

Use scouts for verifiable facts, bounded analysts or workers for fixed criteria, operators for defined procedures, analysts or implementers for independent judgment, reviewers for a named risk and critical agents for a named hard problem. Choose the role separately from the model.

Once inputs are ready, use native delegation. Specify scope, sources, permitted writes, acceptance checks, role and the model/effort pair with a brief reason. Share only needed context (`fork_turns="none"` unless the user authorizes full history). Separate CLI or API model calls require user authorization.

The outcome owner performs the checks and revisions within their scope. Return an in-scope finding to that owner when role, permissions, pair and context still fit. When an independent review is required, the reviewer rechecks the affected result. If the work changes, assess the remaining decision, implementation or verification separately. Change the pair through a supported setting or a new child, transferring relevant findings. Tell the user if no allowed pair fits.

## Verification and review

Before a child's first substantive work, check its model and effort against the assignment using the current turn's runtime record. Reuse that check for routine follow-ups in the same child. Check the current turn again if the assigned pair changes, there is reason to doubt the active pair, or the result depends on the exact pair, as in a model comparison. The primary may relay the child and turn IDs, pair and source.

Writes and costly checks require the primary's approval for that turn within the user's authority. If required evidence or approval is missing, notify the primary and wait briefly if it is expected. Stop the affected work and report the reason if it remains unavailable or the pair mismatches.

Honor required reviews and human or external gates. For blind review, withhold previous verdicts and producer rationale. Disclose exposure and use a fresh reviewer when needed. The primary checks the actual version and supporting evidence before accepting it. Close finished children when supported.

Resolve routine ambiguity within scope. Stop affected work and identify missing or conflicting inputs, changed prerequisites, permissions or capabilities when they prevent acceptance. For transient failures, honor Retry-After and use bounded backoff. Check uncertain outcomes before retrying. Report unavailability and use only suitable models.

## Selected delegation profile: extra-quality

Primary model recommendation: `gpt-6.2-astra`. Primary effort is the user's choice. Use primary Ultra only on explicit request.
Child models: Luna = `gpt-6-luna`, Terra = `gpt-6.1-terra`, Sol = `gpt-6.2-sol`, Astra = `gpt-6.2-astra`. Efforts: M = Medium, H = High, X = Xhigh, Max = Max. Only these child models and efforts are allowed. Exclude Luna/Max.

### Dispatch decision tree

For an independently verifiable deliverable, use prescribed work for exact procedures with fixed checks unless live state or permissions govern success. Otherwise route a supported conclusion to evidence, a working artifact or changed state to implementation, and a new rule, method, original design or proof to design. If the branch is unclear, use **Astra/H**. Follow a narrower rule only when its condition holds. If several fit one inseparable outcome and the decisive check does not distinguish them, use their nearest common parent. Each narrower category inherits the nearest stated default. Choose another allowed pair when comparable quality and cost evidence favors it for the remaining work. Weigh industry-specific errors when they affect acceptance.

#### Prescribed work — Terra/H

Use this branch for fixed steps, including an exact patch or calculation, when both procedure and checks are settled. A bounded search returns sources meeting the supplied selection rules. Use Luna/H for literal text or data reads, copying, counting, fixed replacement and mapping under complete field rules. Use Terra/H to read labels, positions or relations visible only in an image. Interpreting what the image shows uses evidence judgment. Live state or permissions that govern success use operations.

#### Evidence and explanation — Astra/H

Use the branch default for judging source authority and coverage, explaining facts or existing rules, weighing claims against counterevidence, reconciling quantities or interpreting visual patterns. For feedback confined to the clarity or tone of settled prose, follow the writing branch. Report material gaps and unresolved conflicts. For rule judgments, verify and cite the governing sources, facts and exceptions. For quantitative work, identify the inputs, units and choices needed to reproduce the result. Individual rule applications inherit this default. If establishing disputed facts controls the outcome, use reconstruction below. If the deliverable requires choosing the rules themselves, use design.

- Use Sol/M to combine stated facts in supplied documents. Use Terra/H for a bounded code or log trace that one execution path can explain, or for a review against an accepted reference. Compare actual text, behavior or rendered output with the reference.
- Use Astra/Max to reconstruct conflicting records, a disputed timeline or interacting execution paths. Cite the records supporting each finding and check completeness. For code, use reconstruction when no single path explains the result. Trace the interaction through the actual components. Consider Sol/Max when factual accuracy takes priority over covering every part of a composite question.
- Use Astra/H for a case-file determination when interacting rules, exceptions and facts decide the outcome and both issue coverage and fidelity to the record determine acceptance. Verify decisive facts and governing sources, including external authorities separately.
- Use Astra/Max for hard questions requiring independent solving or domain knowledge and graded solely on a fixed answer, including valuations under settled assumptions. When the question already warrants Max, use Sol/Max for research-paper mathematics with comparable offline math tools (ArXivMath) if only the independently checkable final answer is graded. For research physics with offline tools comparable to CritPt v2 and only the final answer graded, use Astra/H. Astra/M is a lower-cost option for this task. If the proof is graded, use derivation.

#### Implementation, operation or recovery — Astra/X

Use the branch default for an exploratory tool workflow or an editable model whose dependencies must survive changes. For an editable model, reopen the native file, vary inputs and check dependent formulas, geometry or assembly constraints. For timed media, check rendered sequence and timing against the source where applicable.

- Use Terra/H to draft, revise or review wording when the content and claims are settled. For software, default to Terra/H. Test a feature against its contract, a fix against the failing case, and a refactor against existing behavior.
- Use Astra/X for integration when correctness must hold across components. Use the component default for an endpoint accepted by its interface contract. Assign one integration owner to verify the real end-to-end path. If shared state or ordering blocks testing, one owner proves the smallest working path first. Component owners fix local defects. The integration owner coordinates interface repairs and reruns the full path. A separate test suite can have its own owner.
- Use Astra/Max for a state- or permission-constrained workflow with established steps and branches. Verify workflow constraints, including permissions and the order of required state transitions, and check the final state across affected systems. If tool feedback must reveal a workable path, use the exploratory workflow default.
- Use Astra/X for iterative parametric CAD with native geometry and constraint checks. Use Astra/Max when the user prioritizes the best supported CAD quality, geometry changes affect dependent assemblies and the budget permits.
- Use Astra/X to restore an unfamiliar environment and repeat the recovery check. Use Astra/X for scientific computation under a settled method. Validate the numerical error, convergence or statistical uncertainty that controls acceptance. Use Astra/Max directly when comparable work supports an accuracy or validation gain material to this task. When integration determines success, use the software rule.
- For a specified UI, render and test affected sizes, states and interactions. Use the browser 3D pair below also for implementation when the assignment delivers the substantial 3D scene or interaction itself and is judged on that experience. Local asset replacements and unrelated code retain their own route.

#### Design, method or derivation — Astra/H

Use the branch default for new premises, system contracts, evaluation standards or original visual explanations. Check whether a rule decides the intended cases or a diagram communicates its claim to its audience.

- Use Astra/Max to design assumptions, methods and observables together.
- Use Astra/Max for a sustained difficult proof, derivation or counterexample. Check the argument step by step. For formal work, verify the exact target with its specified proof checker.
- Use Astra/H for original 2D interface layout or interaction. Use Astra/X when interacting screens or flows must be designed and tested together.
- Use Sol/Max for substantial interactive browser 3D. Test the scene's interactions and, for a whole app, the user flow beyond the scene. Use Astra/Max for a single interactive scene from a concrete visual brief when fidelity and interaction polish govern acceptance.

<!-- codex-delegation-presets:end -->
