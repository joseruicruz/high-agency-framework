# Canonical Artifact Contract

HAF treats documentation as a navigable layer of current project truth, not a second backlog and not a diary.

## Scopes

- `docs/high-agency/`: project-wide current truth.
- `docs/high-agency/initiatives/<date>-<slug>/`: current truth for one initiative.
- Git history and an initiative's bounded history notes: why accepted truth changed.

## Project truth

- `PROJECT.md`: purpose, current product, navigation, and active initiatives.
- `product/context.md`: stable problem, users, value, constraints, and Product principles.
- `design/context.md`, `design/system.md`, `design/tokens.md`: experience and design-system truth.
- `architecture/overview.md`, `architecture/stack.md`, `architecture/standards.md`: structural and stack truth.
- `engineering/development.md`, `engineering/codebase.md`, `engineering/conventions.md`: implementation guidance and codebase map.
- `quality/strategy.md`, `quality/review.md`: verification and review policy.
- `operations/health.md`, `operations/automation.md`: health and recurring-work contracts.
- `ai/`: optional map for several meaningful AI capabilities; create it only when navigation or real reuse warrants project-wide AI truth.
- `decisions/`: only consequential, durable decision records.

## Initiative truth

- Always for an Initiative: `MANIFEST.md` and `STATE.md`; use them for links and status across the shallow slice roadmap, active slice, and proven ready supporting work, not Product definitions or an ideas backlog.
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
