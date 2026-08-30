# AI Product Development

Activate this contract only when AI behavior is central to Product value, product state, or a consequential user decision. It extends the existing owners and artifacts; it does not create an AI teammate, a universal AI initiative, or a mandatory parallel documentation system.

## Explain the AI system before implementation

Give the user a plain-language AI System Card, inline or in existing canonical artifacts, at the depth the work needs:

1. user outcome and why AI is appropriate;
2. what AI may judge, propose, select, or generate;
3. what deterministic software and the user retain authority over;
4. interaction or generation workflow;
5. context, memory, retrieval, tools, and product state available to the model;
6. single, sequential, parallel, routed, agent-controlled, or evaluator-driven calls and why;
7. hard contracts, soft quality expectations, and unacceptable outcomes;
8. verification, correction, failure, retry, fallback, and exit behavior;
9. representative evaluation, latency, and spend plan;
10. current AI execution version.

For one bounded capability, place this truth in `product.md`, `experience.md`, `technical.md`, `verification.md`, and `operations.md` only where each file has a real consumer. Use a project `docs/high-agency/ai/` map only after several meaningful AI capabilities create a navigation or reuse need. Never duplicate executable prompt text into prose.

## Architecture patterns

Start with the simplest credible baseline and select deliberately:

- **Single call:** one bounded interpretation, extraction, classification, or generation task.
- **Prompt chain:** fixed steps genuinely depend on earlier results.
- **Parallel sectioning:** independent analyses consume the same accepted input.
- **Routing:** distinct input categories need different prompts, models, or tools.
- **Single agent with tools:** a conversation must adapt, gather information, and act in a bounded loop.
- **Orchestrator with workers:** the required subtasks cannot reasonably be predicted before seeing the input.
- **Evaluator–optimizer:** an explicit rubric exists and bounded iteration measurably improves the result.

More calls can make each task easier while adding context loss, joins, disagreement, latency, cost, and failure points. Sequential calls require a real dependency. Parallel work must avoid conflicting writes and consume an accepted shared snapshot. Add an agent, stage, repair loop, or evaluator only when representative evidence shows a worthwhile improvement in usefulness, completion, reliability, safety, latency, cost, or human effort.

For multi-call generation, prefer a dependency graph with locally useful outputs over an all-or-nothing chain. Preserve usable partial results, make optional failures visible, and retry locally when safe. Do not require every optional report section to succeed before the user receives value.

## Authority and state

AI output is an untrusted proposal until deterministic software and, where required, a user accepts it. AI may choose which allowed action to request; ordinary software owns which actions exist and whether they execute.

These requirements are the AI-specific application of HAF's [Safety Kernel](safety-kernel.md) and machine-readable invariant mapping. AI architecture may stay simple; activated authority and safety boundaries may not be weakened.

For an AI capability that reads or changes product state:

- expose a small, typed operation or tool registry;
- generate authoritative IDs, arithmetic, references, ordering, permissions, and accepted state deterministically;
- keep proposed and accepted state mechanically distinct;
- validate authentication, ownership, input, allowed transitions, and duplicate execution;
- classify actions by read-only, reversible, consequential, external, financial, destructive, or difficult-to-reverse impact;
- require confirmation or human oversight according to consequence;
- set explicit turn, retry, time, and spend limits;
- preserve prior useful state when a call fails.

Prototype controls may remain small. Add ledgers, replay, concurrency controls, sanitized projections, database-enforced isolation, and stronger auditability only when Production exposure or the learning question requires them.

## Context and tool design

Treat the prompt, model and settings, tools, retrieval/data configuration, message state, output schema, workflow, runtime, and evaluation set as one versioned **AI execution contract**. Change one material variable at a time when comparing behavior.

Keep context to the smallest high-signal set that supports the outcome. Tools should have distinct purposes, unambiguous parameters, token-efficient results, useful error semantics, and least-privilege access. A shared AI runtime may own provider adapters, model configuration, tracing, budgets, and common tool enforcement; feature-owned AI behavior, prompts, tools, schemas, and eval cases stay with the feature unless real reuse justifies promotion.

## Contract-surface and earned-complexity test

For every new AI entity, relationship, stage, hard field, or compatibility promise, state:

- which current user decision consumes it;
- whether it protects a person, fact, money, stored data, authority, or only a Product hypothesis;
- why deterministic derivation or a smaller contract is insufficient;
- whether the user can still receive value when it is absent;
- what evidence would justify making it mandatory;
- when it can be removed.

Use hard contracts for people, supplied facts, money, privacy, ownership, permissions, state changes, basic numeric bounds, and parseable consequential boundaries. Let deterministic code perform bookkeeping. Treat specificity, coherence, distinction, completeness of an unvalidated ontology, style, and usefulness as soft expectations evaluated through representative outputs and Product judgment.

## Evaluation and user verification

Use four distinct evidence lanes:

1. **Deterministic contracts:** schemas, arithmetic, permissions, state, provenance, cleanup, and safe failure behavior.
2. **Provider integration:** real authentication, request/response handling, errors, retries, telemetry, latency, and cost.
3. **Live-model capability:** usefulness, grounding, instruction-following, safety, variation, and consistency.
4. **Product or domain judgment:** whether the output creates the intended user value.

Mocks prove plumbing and controlled failures, not live-model capability. When AI is central, observe real outputs throughout development. For a bounded prototype, run deterministic checks normally, one or two live sentinels after behavior-affecting changes, and a small diverse cohort before a meaningful demo. A sentinel is an early warning that the known path still behaves plausibly. One or two successful sentinels cannot establish reliability, general quality, safety, consistency, or Product value, and must never be described as doing so. Six to ten cases are a useful starting calibration range, not a universal threshold or reliability claim; grow from representative variation, safety boundaries, malformed/recovery paths, should-not-act behavior, and observed failures.

Record model and settings, prompt, tools, context/retrieval, workflow and schema version, dataset, grader/rubric, output and relevant trace, latency, tokens, cost, retries, classification, and Product review when applicable. A broken fixture, runner, schema, cleanup path, or diagnostic makes the run **invalid** and supports no model-quality conclusion. Do not convert retries into first-attempt passes or continue unseen cases through an unqualified harness.

Design verification into the experience: provenance, visible assumptions and uncertainty, comparison with supplied facts, accept/edit/reject, retry, undo, incomplete-output behavior, waiting or background-job behavior, and human escalation where relevant.

Production adds risk-selected repeated trials, baseline comparison, frozen-corpus release evidence, sampled live monitoring, user feedback and transcript review, real failures promoted into the regression cohort, calibrated model graders, alerts, and explicit operational ownership.

## Ownership

- Product owns the capability claim, useful output, unacceptable outcomes, acceptable variation, sufficiency, and human-control boundary.
- Designer owns conversation, verification, correction, waiting, failure, and accessibility behavior.
- Architect owns workflow pattern, deterministic/probabilistic boundaries, state, tools, context, providers, data, failure semantics, and evolution.
- Engineer owns executable prompts, integrations, schemas, runtime behavior, tracing, and implementation evidence.
- QA owns evaluation design, harness validity, datasets, graders, trials, and quality conclusions when activated.
- Steward owns production drift, provider health, latency, spend, feedback, and recurring evaluation contracts.
- Reviewer independently challenges consequential AI claims or promotion when fresh-context review adds value.

## Stop conditions

Stop adding AI architecture when the simplest evaluated pattern meets the accepted Product outcome and risk boundary. Stop an evaluation run on invalid infrastructure, a budget anomaly, or a severe authority or safety failure. Return ambiguous usefulness to Product or domain judgment rather than converting it into a deterministic pass/fail rule.
