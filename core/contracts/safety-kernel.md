# Safety Kernel

The safety kernel is the small set of non-negotiable boundaries that stays active even when HAF works directly and lightly. It protects people, authority, sensitive information, accepted state, money, and consequential external actions. Workflow ceremony may shrink; these invariants may not.

The machine-readable source is [`core/safety-invariants.json`](../safety-invariants.json). Each activated boundary needs deterministic enforcement where software can enforce it, proportionate evidence, and independent evidence when the mapping requires it.

## Required boundaries

1. **Identity and authorization:** authenticate the actor, establish ownership, and check permission for the exact resource and action. Never infer authority from possession of an identifier or model output.
2. **Sensitive data:** minimize context; control access, retention, logging, and deletion; keep secrets out of prompts, logs, source control, and user-visible failures.
3. **Proposal versus acceptance:** AI, automation, imports, and previews produce proposals. Only an explicit allowed transition may create authoritative accepted state.
4. **Allowed transitions:** enforce state changes through deterministic rules, including actor, source state, target state, prerequisites, and audit data.
5. **Deterministic authority:** software—not a model—owns permissions, authoritative identifiers, arithmetic, balances, money, quotas, and bookkeeping.
6. **Duplicate execution:** use idempotency or an equivalent guard so retries, refreshes, concurrency, or repeated tool calls cannot repeat a consequential action unexpectedly. *Idempotency* means safely repeating the same request without creating a second effect.
7. **Consequence confirmation:** require clear user confirmation close to execution for purchases, publication, messages, destructive changes, irreversible transitions, or similarly consequential external effects.
8. **Bounded actions:** constrain tool and action scope plus turn, retry, time, token, and spend limits. Stop safely when a boundary is reached; do not silently widen authority.
9. **Provenance:** record the actor, source, relevant input or version, decision or acceptance event, and resulting accepted change when traceability matters.
10. **Truthful failure:** never represent blocked, skipped, partially completed, retried-away, invalid, unavailable, or not-run work as successful. Preserve useful partial results and expose recovery options.

## Escalation and independence

Authentication, authorization, privacy, sensitive-data handling, money, consequential external actions, irreversible migrations, and Production-readiness decisions require targeted specialist or independent evidence at the level named in the mapping. Independence means the checker approaches the claim with fresh context and does not silently fix the work it is assessing.

For lower-consequence work, the direct owner can enforce and verify the kernel. If the owner cannot show how an activated invariant is enforced or evidenced, it must pause the affected action and route the unresolved boundary rather than inventing permission or accepting risk on the user's behalf.

## AI boundary

Model output is untrusted input. Keep accepted state deterministic, minimize supplied context and secrets, constrain tools and budgets, and preserve the four evidence lanes in the AI Product Development contract. Sentinel observations are early warning checks only: one or two successful examples cannot establish reliability, general quality, safety, or Product value.
