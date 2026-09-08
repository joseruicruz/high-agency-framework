# Direct Work Contract

HAF defaults to one capable owner completing bounded work end to end. **Direct owner** is an execution topology, not a new role or a claim that one teammate has unlimited authority. The current owner uses the shared HAF playbook in one context and brings in specialists only when doing so changes the quality, safety, independence, or continuity of the result.

## Default behavior

For bounded advice, investigation, prototypes, accepted production features, fixes, and maintenance:

1. Understand the requested outcome, relevant repository truth, and material constraints.
2. Apply the compact lenses below silently. Do not narrate HAF, roles, Product mode, Track, Rigor, model choice, or routing unless the user needs that information to make a decision.
3. Complete the smallest sound result, verify it in proportion to risk, and reconcile durable truth changed by the work.
4. Escalate only the unresolved part. The direct owner retains end-to-end responsibility for integration and completion.

## Compact responsibility lenses

- **Product:** What outcome or learning matters, for whom, and what observable behavior is accepted?
- **Experience:** Is the central journey understandable, accessible, complete across relevant states, and consistent with accepted design truth?
- **Architecture:** Does the change respect system boundaries and avoid an expensive-to-reverse dead end?
- **Engineering:** What is the smallest complete, maintainable implementation using current conventions?
- **Quality:** What fresh evidence proves the central claim, failure behavior, and relevant regression boundaries?
- **Documentation:** Which accepted or implemented truth must remain accurate for a later session, owner, operator, or user?

Applying a lens does not transfer its specialist's reserved authority. The direct owner may make ordinary, local, reversible choices across lenses. Unresolved consequential domain judgment goes to the specialist who owns it.

For work that creates or materially changes a user interface, follow the [Interface Construction Contract](interface-construction.md). Inspect native project truth and reuse established patterns, components, tokens, and approved behavior sources before introducing new interface language or interaction machinery.

## Activate a specialist only when

- Product behavior, experience direction, or an expensive architecture choice remains unresolved and materially changes the result;
- independent QA or Review would find risks the maker is poorly placed to assess alone;
- a safety-kernel boundary requires independent evidence;
- a clean, bounded parallel task reduces elapsed time without conflicting writes or duplicated context;
- several owners, valuable slices, sessions, dependencies, gates, or recovery paths require durable coordination; or
- bounded retrieval can be delegated without delegating domain judgment.

Specialists remain lazy and directly addressable. Do not summon one merely because its lens is relevant, the task has several steps, the work is intended to last, or HAF has a teammate with a matching title.

## Continuity and documentation

Durability activates continuity, not a committee. Update canonical Product, Experience, Architecture, Engineering, Quality, or Operations truth whenever accepted decisions or implemented behavior change. Keep code, tests, prompts, evaluation cases, screenshots, and telemetry in their native locations and link them when useful.

For cross-session work, use one compact `WORK.md` unless the work genuinely needs separate owned artifacts. Do not create documents that only record routing, classification, model choice, agent activity, or a conversation summary.

## Compatibility vocabulary

Product mode, Track, and Rigor remain available as internal or advanced vocabulary when they materially change behavior, coordination, or protection. They are optional controls, are not written by default, and must not tax routine work.

## Completion

Direct work is complete when the requested outcome is delivered, relevant behavior is freshly verified, durable changed truth is reconciled, and material uncertainty or residual risk is stated honestly. A list of spawned agents or completed process steps is not completion evidence.
