# Model Routing

## Recommendation

Inherit the active model and use standard reasoning for bounded work. Escalate capability or effort only when consequence, ambiguity, independence, or difficult reversal earns the added cost.

Model choice is not role seniority. A bounded Product answer may stay on the inherited model; a one-line authorization change may deserve deeper reasoning and independent evidence.

| Tier | Codex preference | Claude preference | Use when |
|---|---|---|---|
| Standard | `gpt-5.6-terra`, medium | `sonnet`, medium | Direct execution, implementation, focused verification, retrieval, maintenance |
| Deep | `gpt-5.6-sol`, high | `opus`, high | Unresolved consequential judgment, surviving ambiguity, trust boundaries, money/data integrity, difficult reversal, consequential review |

The preferences are fallbacks or explicit escalations, not fixed teammate models. Codex custom agents omit a fixed model; Claude teammate definitions use `model: inherit`.

Do not narrate model selection to the user unless availability, cost, policy, or a material trade-off requires their decision. Return to standard reasoning once the consequential question is resolved and remaining work is bounded.
