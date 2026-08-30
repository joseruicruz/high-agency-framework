# Project Knowledge

## Recommendation

Continuously maintain durable product truth, but create no framework paperwork. Documentation should help a later session, owner, operator, or user understand accepted behavior and safely continue the work.

## Progressive structure

Initialize only the project map:

```bash
python3 scripts/haf.py init-project --root .
```

This creates `docs/high-agency/PROJECT.md`. Add or update routes only when they contain real accepted truth:

- `product/` for stable problem, users, behavior, value, and constraints;
- `design/` for experience, accessibility, design-system semantics, and tokens;
- `architecture/` for boundaries, stack, standards, trust, and expensive decisions;
- `engineering/` for codebase maps, development guidance, and conventions;
- `quality/` for verification and review policy;
- `operations/` for health, automation, rollout, recovery, and maintenance;
- `decisions/` for consequential rationale that Git history cannot explain clearly.

Code, executable prompts, evaluation cases, tests, screenshots, telemetry, and reports stay in their native locations and are linked when useful.

## Active work

Create one compact cross-session work record when continuity helps:

```bash
python3 scripts/haf.py new-work "Checkout recovery" --root .
```

The resulting `WORK.md` holds the outcome, accepted truth, current state, evidence, activated safety boundaries, documentation reconciliation, and next action. Add a separate domain artifact only when independent ownership, size, evidence, or safety makes it easier to maintain.

`new-initiative` remains a compatible alias. Existing folders using `MANIFEST.md` and `STATE.md` remain valid. The validator accepts both layouts and never migrates or deletes old documentation.

Product mode, Track, and Rigor flags remain available for advanced use, but they are optional and are not written by default.

## Change rule

Whenever an accepted decision or implemented behavior changes:

1. update its current canonical file in place;
2. reconcile dependent truth;
3. record consequential rationale only when it would otherwise be lost;
4. leave experiment-only detail out unless it produces reusable learning; and
5. rely on Git for ordinary history instead of creating `*-v2.md` files.

Do not create artifacts for routing, classification, model selection, agent activity, duplicate handoff summaries, or proof that HAF ran.
