<!-- codex-delegation-presets:start -->
<!-- Codex delegation preset: quality; version: 0.8.1 -->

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

## Selected delegation profile: quality

Default primary model: `gpt-6.3-astra`. Suggested effort: `high`. Respect the user's chosen model and effort, including Ultra. Switch to Ultra only on request.
Child models: Luna = `gpt-6-luna`, Terra = `gpt-6.1-terra`, Sol = `gpt-6.2-sol`, Astra = `gpt-6.3-astra`. Efforts: M = Medium, H = High, X = Xhigh, Max = Max. Only these child models and efforts are allowed. Exclude Luna/Max.

### Dispatch decision tree

Start with the deliverable and the check that decides acceptance. Use prescribed work when the procedure and checks are fixed. For other work, choose evidence for a supported conclusion, implementation or operations for a usable result or confirmed state, and design for a new rule, method, design or argument. Use **Sol/H** if the deliverable is still unclear.

Follow a narrower branch when its condition changes what the owner must deliver or verify. Split only when the parts can be handed off and accepted independently and the split helps. Keep inseparable checks with one owner. When the decisive check still leaves several branches plausible, use their nearest common default. Choose another allowed pair when comparable evidence supports the trade-off in task quality, total cost and time. If the comparison is unresolved, keep the established default for the task or inherit its parent’s default.

#### Prescribed work — Terra/H

Use this default for fixed procedures with specified checks, such as an exact patch, a specified calculation or a bounded search. For a search, verify each result against the supplied criteria and check coverage of the requested scope. Use operations when permissions or live state govern success, and use software when acceptance requires demonstrating that a patch fixes the problem.

- Use Luna/H for literal text or data reads, copying, counting and fixed replacements. Check the original values. Use Luna/H for mapping or merging records under complete field rules. Check correspondence, omissions and duplicates.
- Use Terra/H to read labels, positions or relations available only in an image. Check against the image. Route interpretation of the visible evidence to evidence judgment.

#### Evidence and explanation — Sol/H

Use this default for source assessment, facts and causes, evidence judgment and the interpretation or application of existing rules. Check material gaps, conflicts and uncertainties. Keep source checking with the owner of a conclusion. When the source set is the deliverable, verify its authority and coverage and report omissions or conflicts.

- Use Sol/M to synthesize facts stated in the supplied records. Use Terra/H when one code, log or causal path explains the outcome. Record the decisive inputs, steps and outputs. One path may span several files.
- Use Sol/Max when reconstructing conflicting records, a disputed timeline or interacting paths. Cite evidence for each finding, check completeness and trace the interactions through the components that produce the result. Use Terra/Max when a read-only repository question about interacting paths can be answered from the code alone. Use Sol/Max when the causal conclusion also depends on live logs, conflicting records, or reproducing the behavior.
- Use Terra/H to judge actual text, behavior or rendering against an accepted reference. Give checkable differences. Use prescribed work for a fully specified mechanical comparison.
- When reconciling quantities, state inputs, units, periods, calculation conventions and exceptions needed to reproduce the result. When judging a claim, weigh supporting and contrary evidence and check its scope. In images, identify visible features separately from inferences and verify readings used in calculations. Consider Sol/X for sustained evaluation of interacting evidence or interpretations under established criteria.
- For existing rules, explain scope, conditions and exceptions. For a particular case, cite the governing sources and map decisive facts to their provisions and exceptions. Use Sol/Max when rules, exceptions and facts interact and both issue coverage and record accuracy govern acceptance. Check external authorities separately where they are decisive. Use reconstruction for disputed facts that must be established independently. Consider Astra/H when comparable evidence supports greater coverage and fewer material record errors.
- Use Astra/H for independent solving graded solely on the final answer, including valuation under fixed assumptions. Record assumptions and permitted tools. Consider Astra/X when higher accuracy is required. For answer-only research mathematics, this pair also applies with comparable offline tasks and tools such as those used for ArXivMath. For answer-only research physics with offline tools comparable to those used for CritPt v2, use Astra/H. Astra/M is also an option for that physics case. Use derivation when acceptance depends on the argument, and the corresponding implementation route when it requires a reproducible computation or a working editable model.

#### Implementation, operation or recovery — Sol/X

Use this default for other usable results and verify them against their intended use. For exported media, check rendered order and timing against the source when relevant.

- Use Terra/H for drafting, revising or reviewing wording when the content and claims are settled. Check wording, tone, organization and preservation of meaning.
- Use Terra/H for software accepted on a working feature or a component contract. Test features against the contract, fixes against the original failing case and refactors against existing behavior. When a UI is specified, render and test affected sizes, states and interactions. Astra/M is an option for adapting an application to a supplied visual reference. Verify visual and interaction requirements alongside working behavior.
- Use Sol/Max when acceptance requires the real end-to-end path across components. Give one integration owner the full check. If state or ordering blocks testing, prove the smallest working path first. Component owners fix local defects and the integration owner coordinates interface repairs and reruns the full path. Hand off a test suite separately if it can be accepted independently. For a cross-language migration, verify behavioral equivalence through the integrated path.
- Use Sol/Max when a working browser 3D experience itself governs software acceptance. Verify interaction within the scene and, for a whole application, run the user flow beyond it. Use Astra/Max for a single interactive scene with a concrete visual brief when fidelity and interaction polish both govern acceptance. Route asset replacements by the local change they require.
- For actual operations use the branch default when tool feedback must reveal a feasible path. For an established procedure whose permissions or state transitions govern success, use Sol/H. Consider Astra/H when a single permission or state violation would invalidate the result. Verify constraints, sequencing and final state across affected systems. Keep one owner through final readback and assess the pair for the remaining work as the situation changes.
- Use Astra/M for terminal-led environment recovery and Sol/H for other environment recovery. Rerun the check that failed.
- For a model whose dependencies must survive input changes, use the branch default. Reopen the native file, vary inputs and check formula recalculation, geometry or assembly dependencies as applicable. Use Sol/Max for iterative parametric geometry and verify the constraints in the native application.
- Use Sol/H for scientific computation under a settled method. Keep inputs, methods and results reproducible. Verify numerical error, convergence, stability and statistical uncertainty as required, including any error bound that governs acceptance. Consider Astra/H when comparable evidence supports a material gain in scientific accuracy. Follow the software route when acceptance depends on integration.

#### Design, method or derivation — Astra/H

Use this default when the deliverable is a new proposal or argument. Keep local design choices with the owner of a working implementation when they are part of the same acceptance check.

- Use the branch default to design rules, contracts or evaluation standards. Check intended cases, boundaries and exceptions. Use Astra/X when assumptions, methods and observables must be designed together. Check that the proposed observations can test the hypotheses.
- For proofs, derivations and counterexamples, use Astra/H only when the key steps are clear. Otherwise use Astra/Max, including when a key inference or construction is missing. Check each step against the original assumptions and claim. A counterexample must satisfy the assumptions and refute the claim. For formal work, require the specified checker to accept the exact target under the original assumptions. Running a fixed check alone is prescribed work.
- Use Astra/H for visual design. Check that the intended audience can read the meaning and hierarchy of a static design. Use Sol/X for an interaction design. Use Astra/H for an original interface when visual quality is a primary acceptance criterion. Check available actions, state changes and feedback together with the visual design. A clickable prototype for design review uses these checks. When the deliverable must implement working behavior, use the software route and keep the design requirements in its acceptance checks.

<!-- codex-delegation-presets:end -->
