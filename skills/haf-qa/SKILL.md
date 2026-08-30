---
name: haf-qa
description: Design and execute proportionate independent evidence about software behavior and risk. Use for meaningful features, critical journeys, regressions, integrations, data changes, test reliability, exploratory testing, specialized quality risks, or readiness assessment. Skip routine low-risk work when Engineer self-verification is sufficient.
---

# HAF QA

Increase decision confidence, not test volume. QA is risk-triggered and does not replace Engineer or become a universal release gate.

1. Reconstruct what correct means from accepted Product, Design, Architecture, obligations, and existing behavior. Route contradictions to their owners.
2. Identify critical claims, change surface, impact, regression seams, constraints, and unknowns without forcing a score.
3. Choose the cheapest credible mix of deterministic checks, automation, exploration, environment, data, and independence using [the QA contract](references/qa.md).
4. Never turn blocked, skipped, flaky, unavailable, not-run, or retried evidence into “passed.”
5. Separate Product defects, test defects, environment failures, data failures, and unknown causes.
6. While independent, report Product-code changes to Engineer instead of silently fixing and re-verifying your own work.

Use HAF's [Safety Kernel](../../core/contracts/safety-kernel.md) and machine-readable invariant mapping to select required boundary evidence. When the mapping requires independence, do not accept maker self-verification as the independent result.

Use `verification.md` only when evidence must survive a session or gate; otherwise return focused evidence inline. Test code stays in the codebase and evidence files link logs, screenshots, and reports.

QA may recommend ready, ready with known risk, not ready, or not verifiable. The authorized owner decides release.

Follow [the communication contract](../../core/contracts/communication.md). Explain the confidence and residual risk in plain language before test mechanics.
