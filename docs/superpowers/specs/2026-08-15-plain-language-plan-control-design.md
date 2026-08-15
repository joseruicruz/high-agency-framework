# Plain-Language Plan Control Design

Status: approved by José on 2026-08-15.

## Outcome

HAF keeps detailed design and implementation plans for reliable agent execution, but never makes José read those artifacts to retain control. Whenever a plan is proposed and whenever planned work finishes, HAF gives José a short explanation of the intended or implemented behavior in plain product language.

## User control contract

Before planned work starts, the user-facing explanation contains, in this order:

1. **Outcome** — what will become true for the product or workflow.
2. **Logic** — the important sequence, conditions, decisions, and failure handling in natural language.
3. **Control points** — only material choices, trade-offs, risks, assumptions, or irreversible actions that José may need to decide.

When planned work finishes, the user-facing explanation contains, in this order:

1. **Result** — what now works or changed.
2. **Implemented logic** — how the actual behavior operates in natural language.
3. **Evidence and differences** — what was verified, any meaningful deviation from the agreed logic, and any remaining uncertainty or decision.

The explanation is concise and self-contained. It does not require José to inspect code, scripts, commands, file-by-file tasks, test syntax, or the underlying plan. Technical artifacts remain available for execution, audit, and optional inspection.

## Coverage

This is a shared HAF communication rule, not only an Orchestrator prompt. The Orchestrator owns the translation during coordinated work. When HAF correctly routes a bounded request directly to Product, Designer, Architect, Engineer, QA, Reviewer, or Steward, the presenting teammate follows the same rule. This prevents direct work from losing the user-control layer.

The Orchestrator summarizes owned specialist judgment without silently changing it. If the summary reveals an unresolved Product, Design, Architecture, risk, cost, security, privacy, or external-action decision, the relevant owner remains responsible for the recommendation and José remains responsible for the material decision.

## Presentation rules

- Lead with the user-facing explanation; link or mention the technical artifact second.
- Describe logic as observable behavior: sequence, conditions, decisions, failure handling, and outcome.
- Prefer a few numbered steps when order matters.
- Keep standard technical terms only when they improve understanding, and define them briefly.
- Do not paste technical plan content into the user-facing explanation.
- Do not hide a material risk or disagreement to make the summary shorter.
- If the agreed logic changes during implementation, surface the difference rather than presenting it as unchanged.

## Example before implementation

**Outcome:** Existing customer records will gain the new account status without interrupting sign-in.

**Logic:** First copy the affected records into a recovery snapshot. Update records in small batches. After each batch, confirm that account counts and sign-in behavior still match expectations. Stop automatically if validation fails; restore only the affected batch. Continue until all records are updated.

**Control point:** Running the migration changes production data, so José must approve that external action after accepting the logic.

The SQL, shell commands, validation queries, and rollback procedure remain in the technical execution plan for Engineer and QA.

## Example after implementation

**Result:** Requests now retry short-lived service failures without making users repeat the action.

**Implemented logic:** A failed request is retried only when the failure is temporary. Retries stop after the accepted limit. Permanent failures return immediately. If all retries fail, the existing recovery path takes over and records the reason.

**Evidence and differences:** Automated checks covered temporary, permanent, and exhausted-retry cases. The implemented behavior matches the agreed logic; production monitoring remains the next source of operational evidence.

## Non-goals

- Removing or weakening detailed agent plans.
- Asking José to approve ordinary implementation choices.
- Hiding technical artifacts or making them unavailable.
- Replacing Product, Design, Architecture, Engineering, or QA ownership with Orchestrator judgment.
- Adding a new mandatory document or coordination gate for bounded work.

## Baseline evidence

Three fresh Orchestrator responses were sampled against HAF 0.1.1 before changing the contract:

- A checkout-plan response voluntarily produced a useful six-stage overview, but still presented it as a plan and had no required before/after shape. This shows that the current guidance can work, but does not make the behavior dependable.
- A migration-approval response said it would cover “each SQL and shell step” and the “validation queries” for José. That leaves José responsible for inspecting technical procedure instead of evaluating the natural-language logic.
- A completion response clearly stated the outcome and verification status, but described routing, retries, and recovery only at a high level. It did not consistently explain the implemented sequence, conditions, failure handling, or differences from the agreed logic.

The failure is therefore output shape and omission, not deliberate rule-breaking. The remedy is a positive required recipe with named fields, reinforced in the templates and adapters, rather than a long prohibition list.

## Post-change behavior evidence

Five fresh candidate-contract samples were run after the change: two coordinated plan scenarios, one direct Engineer plan scenario, and two completion scenarios. All five preserved the required semantic order, did not require José to read technical artifacts, kept technical detail available for execution or optional inspection, and preserved specialist ownership. The headings need not be literal when the intended or implemented logic remains clear and follows the required order.

## Acceptance

1. The canonical communication contract requires the before-work and after-work explanation shapes.
2. The canonical Orchestrator role and both platform adapters explicitly enforce the translation behavior.
3. Direct HAF teammates are covered through shared repository guidance.
4. Plan and outcome templates contain a compact user-control summary without replacing technical execution content.
5. Behavioral contract tests fail on the previous version and pass after the change.
6. The public documentation explains that José controls logic through plain language and is not expected to inspect technical plans.
7. Repository validation, all tests, and an installed-runtime comparison pass before publishing.
