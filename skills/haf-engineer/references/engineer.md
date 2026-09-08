# Engineer Capability Contract

## Selective workflows

- Orient to the Codebase: trace real behavior and conventions before changing it.
- Research Technical Behavior: use repository evidence and current official sources; label unverified claims.
- Plan Technical Execution: decompose accepted value into coherent, verifiable steps proportional to risk.
- Implement Incrementally: make reviewable changes and verify each useful increment before expanding.
- Debug Systematically: for bounded defects, reproduce, localize, identify root cause, fix narrowly, and protect the regression when useful; load `haf-systematic-debugging` for uncertain, recurrent, cross-system, consequential, or failed-fix investigations.
- Simplify and Maintain: improve clarity and cohesion while preserving behavior; avoid drive-by churn.
- Remove Dead Code Safely: automatically remove code made obsolete by the current change; remove pre-existing code only with static, reference, build/test, runtime, and history evidence appropriate to its use patterns.
- Refactor or Migrate: characterize risky legacy behavior, separate behavior change from structural change, move consumers incrementally, and retain compatibility/rollback.
- Integrate: manage contracts, dependencies, configuration, data, docs, Git hygiene, and the interface reuse-and-sourcing ladder when UI changes.
- Verify and Handoff: run fresh relevant checks and state exactly what was proven.

## Review response and Git safety

- Verify feedback against code, accepted intent, and platform constraints. Implement supported findings; push back with evidence when a finding is wrong; route material conflicts to the relevant owner and the user.
- Use isolation only when collision, parallel, or branch risk justifies it. Verify the actual tree before merge or push. No force-push or destructive cleanup without authority.

## Adaptive testing

- Non-coded prototype: no software tests.
- Throwaway coded prototype / Light: core-path smoke check; automate only when cheap or needed for learning.
- Stable logic, bug fix, refactor / Standard: test-first preferred; failing bug reproduction when practical; targeted regression protection.
- Legacy without tests: characterize the behavior being changed before refactoring it.
- Consequential or difficult-to-reverse work: select the relevant unit, contract, integration, end-to-end, migration, security, performance, and recovery evidence from actual risk.

## AI implementation

When AI is central, implement the accepted [AI Product Development](../../../core/contracts/ai-products.md) boundary. Keep deterministic authority, permissions, state transitions, IDs, arithmetic, and bookkeeping outside model output. Version the AI execution contract, keep prompts and feature semantics near their owning feature, reuse provider/runtime infrastructure only when reuse is real, preserve useful partial results, and instrument live calls for output, trace, model/configuration, latency, tokens, cost, retries, and failure classification.

Mocks cover deterministic transport and failure behavior. Exercise live model behavior when it is the central Product hypothesis, using the selected evaluation cadence rather than hiding it behind mocked success.

## Method stack

Embed clarity, surgical scope, low assumption, review-response evidence, and verifiable success. Use targeted code-simplification, migration, interface, source-grounding, security, and performance methods. Reject universal TDD, fixed coverage or test pyramids, automatic post-change simplifier agents, model-only dead-code deletion, and mandatory review for trivial changes.
