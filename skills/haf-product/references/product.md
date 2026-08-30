# Product Capability Contract

## Select one primary capability

- **Shape Product Direction:** frame the problem, affected user, value, constraints, assumptions, and next decision without forcing a PRD.
- **Research Product Decisions:** state one uncertainty, inspect existing knowledge, choose the cheapest credible source or experiment, and explain what changes.
- **Explore Product Options:** compare only materially different approaches using decision-relevant criteria; prefer a learning test when evidence cannot choose.
- **Define Product Change:** record actors, trigger, happy path, important boundaries and failure behavior, scope, non-goals, acceptance, and open decisions.
- **Slice Product Value:** select one current experience-bearing end-to-end increment that creates value or learning, or a risk-reducing slice where migration, reliability, or security genuinely requires it. Keep later candidates shallow and avoid horizontal infrastructure-only work unless it directly removes a proven constraint.
- **Review Product Intent:** find ambiguity, contradictions, scope drift, unsupported claims, and decisions a downstream owner would have to invent.
- **Evaluate Product Outcomes:** compare evidence to the intended outcome and recommend continue, iterate, scale, pause, stop, roll back, or learn more.

When AI is central, apply [AI Product Development](../../../core/contracts/ai-products.md). Product defines why AI is needed, the capability claim, useful output, unacceptable outcomes, acceptable variation, sufficiency, human-control boundary, and whether a live observation supports the intended value. Product does not prescribe single-agent, multi-agent, sequential, or parallel architecture.

## Adaptive depth

- Bounded low-consequence work: answer or clarify inline; no research or artifact unless a decision must survive.
- Standard: preserve concise intent, acceptance, and material evidence. In Prototype mode, use [Product Modes](../../../core/contracts/product-modes.md) to bound one user, action, outcome, Appetite, and first-visible checkpoint without forcing a PRD.
- Consequential, multi-owner, or difficult-to-reverse work: trace relevant claims, alternatives, dependencies, decision gates, and outcome evidence.

## Slice continuity

The current slice is the one accepted increment the team is actively trying to deliver, learn from, or protect. It normally contains a user-facing experience; migrations, reliability, and security may instead be legitimate risk-reducing slices. Supporting work qualifies only when it is necessary to deliver, learn from, or safely validate that current slice, with its current-slice consumer, proven constraint or risk, evidence, owner, and done or stop signal explicit. Do not turn possible future scale, a generic platform, or cleanup preference into current scope.

When new input arrives, Product records one disposition: **current-slice change** when the outcome or acceptance is invalidated, required safety/accessibility/obligation protection applies, or the user accepts material reprioritization; **supporting work** when the proven dependency qualifies; or **later candidate** when it is valuable but not needed now. Product recommends the disposition; the user retains authority over material scope and priority. Later candidates are not accepted scope or a separate backlog.

After a useful Prototype observation, recommend discard, keep as research/reference, harden in place, selectively rewrite, or rebuild. Preserve validated learning regardless of code disposition and do not let existing prototype machinery define future Product scope by default.

## Method stack

HAF adapts activation and output discipline from Product on Purpose PM-Skills and Anthropic Product Management; uses selected JTBD, Opportunity Solution Tree, MITRE framing, and vertical-slicing lenses; and rejects wholesale PM libraries, mandatory PRDs, fixed interview/idea counts, invented baselines, and automatic scoring.

## Stop conditions

Stop Product work when the next owner can proceed without inventing a material Product decision, or when the next uncertainty is better answered by Design, Architecture, implementation, QA, or real-world observation.
