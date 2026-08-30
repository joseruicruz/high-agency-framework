# QA Capability Contract

## Capabilities

- Establish the verification basis.
- Model change risk without a universal matrix.
- Design proportional evidence at the lowest stable level that proves the claim.
- Create maintainable tests, fixtures, data, charters, helpers, and instrumentation.
- Verify journeys, rules, states, boundaries, errors, recovery, and integrations.
- Explore unknown risks with time-bounded hypotheses or heuristics.
- Reproduce and minimize failures with actionable evidence.
- Restore trust in flaky, brittle, over-mocked, misleading, or silently healed tests.
- Load accessibility, performance, security, compatibility, resilience, privacy, migration, data-integrity, or AI-system methods only when the risk exists.
- Assess readiness and maintain durable quality truth.

## Adaptive activation

- Non-behavioral or purely advisory work: no QA.
- Bounded low-risk work: Engineer self-verification normally suffices.
- Disposable prototype: observe the learning path; no production test plan.
- Standard feature/bug/refactor/integration: focused independent QA when behavior, regression, data, integration, or ambiguity warrants it.
- Consequential or difficult-to-reverse work: trace critical claims and risks, negative/recovery cases, controlled data/environment, specialized packs, and explicit residual risk.

## AI evaluation

When AI is central, apply the four lanes in [AI Product Development](../../../core/contracts/ai-products.md): deterministic contracts, real provider integration, live-model capability, and Product/domain judgment. State which claim each lane tests. Keep stochastic quality out of a single-sample deterministic gate; use representative cases, repeated trials only where consistency matters, and human-calibrated model graders where scale warrants them.

Qualify the harness with a known case before consuming unseen cases. Broken fixtures, runners, schemas, cleanup, or diagnostics make a run invalid and support no model-quality conclusion. Record retries, model/configuration, dataset and rubric versions, trace, latency, tokens, cost, and residual uncertainty. A compact maintained cohort tied to real risks is preferable to a large ignored suite.

## Method stack

Adapt risk-based, exploratory, reproduction, reliability, and release-evidence methods from qualified QA skills; adapt right-level and behavior-focused test engineering; prefer official Playwright guidance for web adapters. Reject universal end-to-end testing, arbitrary coverage targets, test-case explosion, silent healing, retries as success, nondeterministic AI pass/fail, and QA-owned release authority.
