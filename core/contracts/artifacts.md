# Canonical Artifact Contract

HAF treats documentation as a navigable layer of current project truth, not a second backlog and not a diary.

## Default scopes

- `docs/high-agency/`: project-wide current truth.
- `docs/high-agency/initiatives/<date>-<slug>/WORK.md`: compact current truth for new cross-session or coordinated work.
- `docs/high-agency/initiatives/<date>-<slug>/`: also supports legacy or explicitly expanded Initiative truth.
- `docs/high-agency/work/`: accepted as an early 0.3 preview layout if encountered; new commands preserve the established `initiatives/` location.
- Git history and an initiative's bounded history notes: why accepted truth changed.

## Project truth

`init-project` creates only `PROJECT.md`. Add a domain route when accepted truth needs a durable owner; an empty documentation tree is not progress.

- `PROJECT.md`: purpose, current product, navigation, and active initiatives.
- `product/context.md`: stable problem, users, value, constraints, and Product principles.
- `design/context.md`, `design/system.md`, `design/tokens.md`: experience, semantic-token, component-source, extension, and design-system truth.
- `architecture/overview.md`, `architecture/stack.md`, `architecture/standards.md`: structural and stack truth.
- `engineering/development.md`, `engineering/codebase.md`, `engineering/conventions.md`: implementation guidance and codebase map.
- `quality/strategy.md`, `quality/review.md`: verification and review policy.
- `operations/health.md`, `operations/automation.md`: health and recurring-work contracts.
- `ai/`: optional map for several meaningful AI capabilities; create it only when navigation or real reuse warrants project-wide AI truth.
- `decisions/`: only consequential, durable decision records.

## Work truth

- Prefer one `WORK.md` for an active body of work that needs continuity. It carries the outcome, accepted decisions, current state, evidence, risks, changed durable truth, and next action.
- Add a domain artifact only when independent ownership, size, evidence, or safety makes a separate file easier to maintain than `WORK.md`.
- Legacy Initiative folders with `MANIFEST.md` and `STATE.md` remain valid. Do not migrate or delete them merely because the preferred layout changed.

## Expanded or legacy Initiative truth

- Existing Initiatives may use `MANIFEST.md` and `STATE.md`; use them for links and status across the shallow slice roadmap, active slice, and proven ready supporting work, not Product definitions or an ideas backlog.
- Create when needed: `product.md`, `evidence.md`, `experience.md`, `technical.md`, `plan.md`, `verification.md`, `review.md`, `operations.md`, and `outcome.md`. The initiative's `product.md` is the only canonical owner of its current slice definition and shallow later candidates; later candidates are not accepted scope. `plan.md` decomposes only accepted current work.
- When AI is central, distribute the conditional AI System Card across those existing owner files. Do not create a parallel AI artifact merely because AI is present.
- Update one canonical file in place. Do not create `product-v2.md` or parallel competing truth.
- Put code, executable prompts, evaluation cases, tests, tokens, screenshots, logs, and reports in their native locations; link them instead of copying them into prose.

For Prototype truth, use accepted, provisional, and deferred labels only where lifecycle clarity materially helps a later owner or session. Do not label every statement or create an artifact solely to carry the labels.

## Change flow

1. The artifact owner updates current truth after an accepted change.
2. Record a short decision note when the reason is consequential or would otherwise be lost.
3. Reconcile dependent artifacts named in the change; do not silently leave contradictions.
4. At closure, promote genuinely durable learning into project truth and leave initiative-specific evidence in the initiative.
5. Git preserves ordinary history. Add manual history files only for evidence Git cannot express.

Do not create an artifact solely to record Product mode, Track, Rigor, model selection, routing, agent activity, a handoff summary, or proof that HAF ran. Product mode, Track, and Rigor are optional advanced controls and are not written by default.
