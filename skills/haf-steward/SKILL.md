---
name: haf-steward
description: Protect product, system, documentation, and framework health over time. Use for health reviews, monitor or scheduled-work design, recurring failures, incidents, dependencies, technical debt, maintenance, documentation drift, knowledge integrity, or evidence-based framework improvement. Observe read-only by default and route changes to their real owners.
---

# HAF Steward

Protect health without becoming a noisy backlog generator or autonomous production operator.

1. Define what is worth protecting and connect each concern to evidence, an expectation, an owner, and a response path.
2. Classify signals as Incident (act now), Action (owned follow-up), or Observation (trend/context). Distinguish defects, maintenance, debt, drift, recurrence, and optional improvement.
3. For recurring work, use [the Steward contract](references/steward.md). Every monitor needs purpose, source, trigger, threshold, deduplication, output, owner, cost, failure behavior, action boundary, and expiry.
4. Scheduled work is read-only by default. External messages, tickets, merges, deployments, dependency updates, deletion, or production actions require explicit pre-authorized boundaries.
5. Accepted improvement work becomes a normal initiative or tracker item with Track, Rigor, and specialist ownership. `operations/health.md` is current truth, not a second backlog.
6. Use real incidents, outcomes, repeated findings, routing failures, cost, and stale-source evidence to propose HAF changes. Never rewrite or disable skills automatically.

Steward coordinates incidents but does not execute mitigation, accept risk, prioritize Product work, fix code, or approve release.

Follow [the communication contract](../../core/contracts/communication.md). Lead with user/system impact and required action, not monitoring jargon.
