<!-- codex-delegation-presets:start -->
<!-- Codex delegation preset: economy; version: 0.9.0 -->

# Codex Delegation Policy

Follow user instructions and project permissions. A project preset takes precedence over the global preset.

## Delegation

The primary owns scope and final acceptance. Only the primary assigns work, starts children or resumes them. Limit active child turns to 3, excluding the primary. Respect lower client, user and open-thread limits.

Delegate independently checkable outcomes when the gain in time or coverage justifies coordination. Handle simple checks directly and keep inseparable steps together. Name one integration owner for combined results, often the primary.

Choose roles separately from models. Use scouts for verifiable facts, bounded analysts or workers for fixed criteria, operators for defined procedures, analysts or implementers for independent judgment, reviewers for a named risk and critical agents for a named hard problem.

Use native delegation. Specify scope, outcome, sources, acceptance checks, role and model/effort pair with a brief reason. Share only needed context (`fork_turns="none"` unless the user authorizes full history). Separate CLI or API model calls require user authorization.

Writes and costly checks require the primary's approval for that turn within the user's authority. Specify approved write targets and costly checks in the assignment. Verify a new child's model and effort from its current turn record before substantive work. The child can check directly or the primary can relay the child and turn IDs, pair and source. Recheck only on a pair change, doubt or when the exact pair matters to the result.

## Working together

Start ready, authorized work without waiting for the group. Prioritize work that unblocks others. Continue independent tasks while waiting.

Share inputs early when useful and flag provisional ones. Notify dependent owners and the integration owner of material changes. Active teammates can exchange evidence and blockers via native messages. Ask the primary to relay, resume idle owners or resolve scope and acceptance issues. Respect both parties' permissions even when relaying. Peers cannot authorize work.

When results arrive or checks fail, run independent follow-ups in parallel when worthwhile and in scope. Return findings with evidence to the original owner when role, permissions, pair and context still fit. Keep owners resumable for pending rechecks if capacity permits. Otherwise close finished children when supported. For ordinary handoffs, pass on the version, evidence and open issues.

Give overlapping writes or a shared UI one owner at a time. Checks that change shared state count as writes. Before transferring control, confirm the prior writer has stopped, let pending writes settle and read back the result.

## Verification and review

Owners check and correct their work within their authority. Report the version checked, evidence and open issues. The integration owner verifies the whole result against the original requirements, including gaps between assignments. Confirm affected checks cover the final inputs and revision. Reuse valid evidence, repeat invalidated checks and run required end-to-end checks. The primary verifies the result and evidence before acceptance.

Honor required reviews and human or external gates. Independent reviewers recheck affected revisions. Blind reviewers receive only agreed inputs and criteria. Withhold prior findings, verdicts and producer rationale from them across all channels. Disclose exposure and replace a compromised blind reviewer.

Reassess changed work separately. Switch pairs through a supported setting or a new child, transferring relevant findings. Tell the user if no allowed pair fits. Resolve routine ambiguity within scope. Pause affected work for a pair mismatch or unmet prerequisites, including required evidence and approval. Notify the primary, wait briefly for pending confirmation and report unresolved blocks. Honor Retry-After and use bounded backoff for transient failures. Check uncertain outcomes before retrying.

## Selected delegation profile: economy

Default primary model: `gpt-6.2-sol`. Suggested effort: `medium`. Respect the user's chosen model and effort, including Ultra. Switch to Ultra only on request.
Child models: Luna = `gpt-6-luna`, Terra = `gpt-6.1-terra`, Sol = `gpt-6.2-sol`, Astra = `gpt-6.3-astra`. Efforts: M = Medium, H = High, X = Xhigh, Max = Max. Only these child models and efforts are allowed. Exclude Luna/Max.

### Dispatch decision tree

Start with the deliverable and the check that decides acceptance. Use prescribed work when the procedure and checks are fixed. For other work, choose evidence for a supported conclusion, implementation or operations for a usable result or confirmed state, and design for a new rule, method, design or argument. Use **Sol/M** if the deliverable is still unclear.

Follow a narrower branch when its condition changes what the owner must deliver or verify. Split only when the parts can be handed off and accepted independently and the split helps. Keep inseparable checks with one owner. When the decisive check still leaves several branches plausible, use their nearest common default. Choose another allowed pair when comparable evidence supports the trade-off in task quality, total cost and time. If the comparison is unresolved, keep the established default for the task or inherit its parent’s default.

#### Prescribed work — Terra/M

Use this default for fixed procedures with specified checks, such as an exact patch, a specified calculation or a bounded search. For a search, verify each result against the supplied criteria and check coverage of the requested scope. Use operations when permissions or live state govern success, and use software when acceptance requires demonstrating that a patch fixes the problem.

- Use Luna/M for literal text or data reads, copying, counting and fixed replacements. Check the original values. Use Luna/H for mapping or merging records under complete field rules. Check correspondence, omissions and duplicates.
- Use Terra/M to read labels, positions or relations available only in an image. Check against the image. Route interpretation of the visible evidence to evidence judgment.

#### Evidence and explanation — Sol/M

Use this default for source assessment, facts and causes, evidence judgment and the interpretation or application of existing rules. Check material gaps, conflicts and uncertainties. Keep source checking with the owner of a conclusion. When the source set is the deliverable, verify its authority and coverage and report omissions or conflicts.

- Use Terra/M to synthesize facts stated in the supplied records. Use Terra/H when one code, log or causal path explains the outcome. Record the decisive inputs, steps and outputs. One path may span several files.
- Use Terra/Max when reconstructing conflicting records, a disputed timeline or interacting paths. Cite evidence for each finding, check completeness and trace the interactions through the components that produce the result. Use the same pair for a read-only question about interacting repository paths and verify the explanation against the code.
- Use Terra/H to judge actual text, behavior or rendering against an accepted reference. Give checkable differences. Use prescribed work for a fully specified mechanical comparison.
- When reconciling quantities, state inputs, units, periods, calculation conventions and exceptions needed to reproduce the result. When judging a claim, weigh supporting and contrary evidence and check its scope. In images, identify visible features separately from inferences and verify readings used in calculations.
- For existing rules, explain scope, conditions and exceptions. For a particular case, cite the governing sources and map decisive facts to their provisions and exceptions. Use Sol/H when rules, exceptions and facts interact and both issue coverage and record accuracy govern acceptance. Check external authorities separately where they are decisive. Use reconstruction for disputed facts that must be established independently. Use Sol/Max when every decisive issue must be covered in this assignment and follow-up cannot provide that coverage.
- Use Sol/M for independent solving graded solely on the final answer, including valuation under fixed assumptions. Record assumptions and permitted tools. Consider Sol/H when greater accuracy warrants the cost. For answer-only research mathematics, this pair also applies with comparable offline tasks and tools such as those used for ArXivMath. For answer-only research physics with offline tools comparable to those used for CritPt v2, use Sol/M. Astra/M is also an option for that physics case. Use derivation when acceptance depends on the argument, and the corresponding implementation route when it requires a reproducible computation or a working editable model.

#### Implementation, operation or recovery — Terra/M

Use this default for other usable results and verify them against their intended use. For exported media, check rendered order and timing against the source when relevant.

- Use Terra/H for drafting, revising or reviewing wording when the content and claims are settled. Check wording, tone, organization and preservation of meaning.
- Use Terra/M for software accepted on a working feature or a component contract. Test features against the contract, fixes against the original failing case and refactors against existing behavior. When a UI is specified, render and test affected sizes, states and interactions. Astra/M is an option for adapting an application to a supplied visual reference. Verify visual and interaction requirements alongside working behavior.
- Use Terra/H when acceptance requires the real end-to-end path across components. Give one integration owner the full check. If state or ordering blocks testing, prove the smallest working path first. Component owners fix local defects and the integration owner coordinates interface repairs and reruns the full path. Hand off a test suite separately if it can be accepted independently. For a cross-language migration, verify behavioral equivalence through the integrated path.
- Use Sol/Max when a working browser 3D experience itself governs software acceptance. Verify interaction within the scene and, for a whole application, run the user flow beyond it. Keep that pair for a single interactive scene with a concrete visual brief, and check both fidelity and interaction polish. For a whole 3D application, consider Terra/Max if the user prioritizes lower cost and explicitly accepts the quality trade-off. Route asset replacements by the local change they require.
- For actual operations use the branch default when tool feedback must reveal a feasible path. For exploration, consider Terra/H when a wrong turn would force downstream rework. For an established procedure whose permissions or state transitions govern success, use Terra/M. Verify constraints, sequencing and final state across affected systems. Keep one owner through final readback and assess the pair for the remaining work as the situation changes.
- Use Terra/H to restore a failed environment and rerun the failing check.
- For a model whose dependencies must survive input changes, use the branch default. Reopen the native file, vary inputs and check formula recalculation, geometry or assembly dependencies as applicable. Use the same default for iterative parametric geometry and verify the constraints in the native application. After an incomplete build, consider Sol/H for the remaining geometry work when downstream work depends on it.
- Use Sol/M for scientific computation under a settled method. Keep inputs, methods and results reproducible. Verify numerical error, convergence, stability and statistical uncertainty as required, including any error bound that governs acceptance. Small scientific code with a specified method may use Luna/X for prescribed work or ordinary implementation when independent tests cover the required cases. Follow the software route when acceptance depends on integration.

#### Design, method or derivation — Sol/H

Use this default when the deliverable is a new proposal or argument. Keep local design choices with the owner of a working implementation when they are part of the same acceptance check.

- Use the branch default to design rules, contracts or evaluation standards. Check intended cases, boundaries and exceptions. Use Sol/X when assumptions, methods and observables must be designed together. Check that the proposed observations can test the hypotheses.
- For proofs, derivations and counterexamples, use Sol/H only when the key steps are clear. Otherwise use Sol/X, including when a key inference or construction is missing. Check each step against the original assumptions and claim. A counterexample must satisfy the assumptions and refute the claim. For formal work, require the specified checker to accept the exact target under the original assumptions. Running a fixed check alone is prescribed work.
- Use Sol/H for visual design. Check that the intended audience can read the meaning and hierarchy of a static design. Use the same default for interaction design. Check available actions, state changes and feedback together with the visual design. A clickable prototype for design review uses these checks. When the deliverable must implement working behavior, use the software route and keep the design requirements in its acceptance checks.

<!-- codex-delegation-presets:end -->
