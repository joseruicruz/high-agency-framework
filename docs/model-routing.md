# Model Routing

HAF uses two model tiers and makes the choice automatically.

| Tier | Codex | Claude Code | Typical work |
|---|---|---|---|
| Deep | `gpt-5.6-sol`, high reasoning | `opus`, high effort | Product judgment, experience synthesis, architecture, consequential review, ambiguous or difficult-to-reverse decisions |
| Standard | `gpt-5.6-terra`, medium reasoning | `sonnet`, medium effort | Bounded implementation, verification, retrieval, maintenance observation, well-specified execution |

There is no Luna/Haiku tier.

## Defaults

- Deep: Orchestrator, Product, Designer, Architect, Reviewer.
- Standard: Engineer, QA, Steward, Researcher.

Defaults are not a judgment about teammate importance. They reflect the normal shape of the work. For example, implementation often benefits more from clear accepted constraints and fast evidence loops than from spending the strongest reasoning model on every edit.

## Escalation

Escalate Standard work when unresolved domain judgment appears; several plausible explanations survive cheap checks; the issue is security-, privacy-, data-, money-, migration-, or recovery-critical; a failure is contested or cross-system; or a consequential review finds a contradiction.

Return to Standard after the deep teammate resolves the decision and creates a bounded handoff.

## Platform difference

Claude agent files carry a default model alias and allow per-invocation overrides. Codex custom-agent files intentionally omit a fixed model because a model declared in the file takes precedence over a spawn choice. The HAF Orchestrator passes the selected Codex model and reasoning effort when it delegates.

This keeps one routing policy even though the two runtimes resolve agent models differently.
