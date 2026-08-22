# Project Knowledge

## Recommendation

Keep a small, predictable documentation layer beside the code. Use it as a map of current truth, not a substitute for reading relevant code and not a record of every conversation.

## Project scope

`docs/high-agency/` contains stable truth for the product:

```text
PROJECT.md
product/context.md
design/context.md
design/system.md
design/tokens.md
architecture/overview.md
architecture/stack.md
architecture/standards.md
engineering/development.md
engineering/codebase.md
engineering/conventions.md
quality/strategy.md
quality/review.md
operations/health.md
operations/automation.md
decisions/
initiatives/
```

Empty routes are acceptable at initialization: they make ownership and navigation explicit. Remove a route if the product genuinely has no consumer for it.

When several meaningful AI capabilities need a shared map, `docs/high-agency/ai/` may index accepted system and evaluation truth. A single bounded AI capability should use the existing owner artifacts instead. Keep executable prompts and evaluation cases with source code and link them; do not duplicate them into prose.

## Initiative scope

Every managed Initiative has `MANIFEST.md` and `STATE.md`. Optional current-truth files are selected by need:

- `product.md`: problem, behavior, scope, acceptance.
- `evidence.md`: decision evidence, provenance, contradictions, confidence.
- `experience.md`: journey, flow, states, content, accessibility, design use.
- `technical.md`: structural direction, boundaries, migration, rollback.
- `plan.md`: valuable slices, technical steps, verification, dependencies.
- `verification.md`: risks, checks, results, residual confidence.
- `review.md`: durable consequential findings and disposition.
- `operations.md`: rollout, health, recovery, monitoring, maintenance.
- `outcome.md`: observed result, decision, promoted truth, residual work.

When AI is central, these existing files collectively carry the conditional AI System Card: Product capability and authority, verification/correction experience, technical workflow and context, evaluation evidence, and Production operations. AI presence alone does not make every file necessary.

## Canonical lifecycle

Update the current file in place as the team learns or changes direction. Do not create `technical-v2.md`. Git records ordinary change history. Add a decision record only when the rationale, alternatives, or reversal conditions would otherwise be lost.

When one accepted change affects another owner's truth, name the dependency and reconcile it. For example, an accepted Product behavior change may require updates to `experience.md`, `plan.md`, and verification basis. The Product file is not complete merely because it was edited.

At closure, promote only durable learning into project truth. Initiative-specific evidence remains with the initiative.
