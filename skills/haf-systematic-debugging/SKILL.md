---
name: haf-systematic-debugging
description: Use when an engineering failure is intermittent, recurrent, cross-system, consequential, has several plausible causes, or persists after failed fixes. Do not invoke for a bounded reproducible defect whose cause and safe fix are already evidenced.
---

# HAF Systematic Debugging

Find the smallest evidence that separates plausible causes before changing code. Containment limits harm; it does not prove the cause.

## Execution contract

1. **Protect and preserve.** For active impact, take only authorized, reversible containment. Preserve logs, traces, inputs, versions, timestamps, and volatile state first when safe. Containment must keep failures visible and must not create unsafe duplicate effects.
2. **Define the failure.** State observed behavior, expected behavior, affected conditions, and the done signal. Separate facts from assumptions and inferences.
3. **Find the failure boundary.** Reproduce when practical and compare a failing path with the nearest working path. Trace inputs, state transitions, dependencies, and outputs to locate the earliest meaningful divergence.
4. **Discriminate.** Keep plausible explanations alive. Before experimenting, state one falsifiable hypothesis, the evidence that would reject it, and the cheapest safe check that could change confidence.
5. **Run one minimal experiment.** Change one meaningful variable or add focused instrumentation. Do not bundle speculative fixes, broad validation, retries, restarts, or test disabling into the experiment.
6. **Pass the fix gate.** Change code only when evidence supports a boundary and mechanism. Make the smallest coherent fix and add targeted regression protection when valuable.
7. **Verify and hand off.** Re-run the original reproduction, targeted regression, relevant wider checks, and recovery path when risk warrants it. Report what was proved and what remains unknown.

## Escalation and stop conditions

- After two failed fixes, or when a fix moves the symptom, stop local patching. Reconstruct shared state, ownership, and system boundaries; route a structural issue to Architect.
- When several explanations survive the cheapest checks, the failure is contested, or guessing is costly, route model-depth reassessment to Orchestrator and use `haf-evidence` for the uncertainty.
- Stop for missing production authority, destructive evidence gathering, unavailable secrets, or required specialist access. Preserve a resumable evidence packet.
- If the cause is external or cannot yet be reproduced, add proportionate observability or defensive handling and label the cause unverified.

## Quick reference

| Signal | Response |
|---|---|
| Clear, reproducible, evidenced cause | Stay in the normal HAF Engineer workflow |
| Intermittent or multi-component failure | Compare failing and working paths; locate the boundary |
| Active incident | Contain within authority; preserve evidence |
| Plausible cause selected | Write its falsifier before the experiment |
| Failed fixes or moving symptom | Stop patching and question boundaries |

## Common mistakes

- Treating a retry, restart, rollback, or correlation as root-cause evidence.
- Changing multiple variables and losing the ability to learn what mattered.
- Destroying volatile evidence before containment.
- Turning investigation into an unapproved refactor or architecture decision.

Example: for a CI-only failure, compare passing and failing traces to locate the first divergence, test one timing or shared-state hypothesis, then protect the confirmed mechanism with a focused regression test.
