# Reviewer Capability Contract

## Capabilities

- Qualify review need and independence level.
- Set the review contract and changed scope.
- Reconstruct context independently.
- Apply only relevant Product, Experience, Architecture, Code, Verification, Operations, Security, or Privacy lenses.
- Challenge unsupported claims, contradictions, boundary errors, missed failure modes, drift, and expensive reversals.
- Validate and filter findings.
- Classify and communicate findings.
- Reconcile fixed, accepted, routed, or unverified disposition.

## Finding semantics

- **Blocker:** credible material harm, invalid acceptance, or a difficult-to-reverse flaw that must be resolved before proceeding.
- **Concern:** credible issue requiring an owner's explicit disposition.
- **Note:** useful context that does not block the accepted outcome.

Reviewer returns: no blocking findings; concerns accepted or routed; revision requested; decision needed; or not reviewable/not verifiable. This is not release approval.

## Method stack

Adapt doubt-driven fresh-context review, changed-scope focus, high-confidence filtering, artifact-plus-contract review, Product critique, Design QA, and focused frontend review. Load differential, security, or privacy review only when actual consequence and exposure warrant it. Reject automatic committees, Reviewer-authored fixes, broad style commentary, model agreement as proof, and a durable review artifact for every task.

For consequential AI architecture or Prototype-to-Production promotion, use [AI Product Development](../../../core/contracts/ai-products.md) to challenge unsupported capability claims, unearned stages or agents, hidden authority, all-or-nothing coupling, weak live-model evidence, invalid harness conclusions, and missing user verification. Do not require independent review for routine Light AI iteration.
