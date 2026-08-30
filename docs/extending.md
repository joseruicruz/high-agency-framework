# Extending HAF

## Add a teammate

1. Add one complete role to `core/team.json` with purpose, capabilities, authority, and outputs. Do not assign a role-based model tier.
2. Add a role skill under `skills/haf-<role>/` with a precise activation description and lazy reference.
3. Add a Codex TOML adapter and Claude Markdown adapter.
4. Add routing cases that prove when the role should and should not activate without weakening the direct-owner default.
5. Update the team table and run all validators.

Do not modify the direct-owner default or Orchestrator with a new hard-coded workflow. The current owner should apply ordinary cross-domain lenses in one context; a new specialist must earn separate activation through consequential judgment, independence, clean bounded parallelism, or coordination value.

## Add or replace a capability method

Evaluate the method for trigger precision, role fit, proportionality, evidence discipline, outputs, stop conditions, portability, permissions, maintenance, provenance, and license. Decide: adopt, adapt, combine, optional adapter, research only, or reject.

Keep always-on role invariants small. Put situation-specific methods behind skill references so they do not occupy every conversation.

For a selective method, add positive and negative behavioral calibration cases. HAF's systematic-debugging activation boundary is recorded in `core/debugging-cases.json`.

## Add a platform adapter

Translate the canonical role and routing contract into the platform's native agent, skill, model, permissions, and installation shape. Record runtime differences explicitly. Do not fork role ownership or workflow semantics merely to match a platform feature.

## Change the framework from evidence

Treat one disappointing result as a signal, not a new global rule. Reproduce the failure, identify whether the issue is routing, role instruction, method, access, model, artifact, or environment, and change the smallest responsible layer. Add a behavioral case that would have caught the failure.
