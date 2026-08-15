# Plain-Language Plan Control Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Preserve detailed HAF plans for agent execution while requiring a concise natural-language explanation of planned and implemented logic for José.

**Architecture:** Extend the canonical communication and Orchestrator contracts first, then mirror the behavior into the role registry, both platform adapters, shared Codex guidance, initiative templates, and public documentation. Protect the cross-file contract with structural behavior tests and release the aligned package as version 0.1.2.

**Tech Stack:** Markdown contracts and templates, JSON manifests and role registry, TOML/YAML/Markdown agent adapters, Python `unittest` contract tests, standard-library installer.

## Global Constraints

- Detailed technical plans remain authoritative inputs for agent execution and verification.
- José must be able to evaluate outcome and logic without reading code, scripts, commands, file-by-file steps, or test syntax.
- The before-work explanation order is Outcome, Logic, Control points.
- The completion explanation order is Result, Implemented logic, Evidence and differences.
- Direct specialist routes must follow the same behavior as coordinated Orchestrator routes.
- Do not add a mandatory artifact, approval gate, or new role.
- Keep Codex and Claude adapters behaviorally equivalent.
- Update all release manifests to exactly `0.1.2`.

---

### Task 1: Add and release the plain-language control contract

**Files:**
- Modify: `tests/test_contracts.py`
- Modify: `core/contracts/communication.md`
- Modify: `core/team.json`
- Modify: `skills/haf/SKILL.md`
- Modify: `skills/haf/references/orchestrator.md`
- Modify: `agents/haf-orchestrator.md`
- Modify: `adapters/codex/agents/haf-orchestrator.toml`
- Modify: `adapters/codex/AGENTS.fragment.md`
- Modify: `core/templates/initiative/plan.md`
- Modify: `core/templates/initiative/outcome.md`
- Modify: `README.md`
- Modify: `CHANGELOG.md`
- Modify: `.codex-plugin/plugin.json`
- Modify: `.claude-plugin/plugin.json`
- Modify: `.claude-plugin/marketplace.json`

**Interfaces:**
- Consumes: the accepted design in `docs/superpowers/specs/2026-08-15-plain-language-plan-control-design.md` and existing communication/ownership contracts.
- Produces: one canonical behavior expressed consistently across HAF runtime sources, adapters, templates, documentation, tests, and version metadata.

- [ ] **Step 1: Add failing contract tests**

Add a new test that requires the shared communication contract to contain the two user-facing shapes and explicit independence from technical artifacts:

```python
def test_plan_and_completion_communication_preserve_user_control(self):
    communication = (ROOT / "core/contracts/communication.md").read_text().lower()
    for phrase in (
        "outcome, logic, and control points",
        "result, implemented logic, and evidence and differences",
        "does not require josé to read",
        "code, scripts, commands",
    ):
        self.assertIn(phrase, communication)

    orchestrator_surfaces = (
        ROOT / "core/team.json",
        ROOT / "skills/haf/SKILL.md",
        ROOT / "skills/haf/references/orchestrator.md",
        ROOT / "agents/haf-orchestrator.md",
        ROOT / "adapters/codex/agents/haf-orchestrator.toml",
    )
    for path in orchestrator_surfaces:
        text = path.read_text().lower()
        self.assertIn("outcome", text, path)
        self.assertIn("logic", text, path)
        self.assertIn("control", text, path)
        self.assertIn("implemented logic", text, path)

    shared_guidance = (ROOT / "adapters/codex/AGENTS.fragment.md").read_text().lower()
    self.assertIn("direct", shared_guidance)
    self.assertIn("technical plan", shared_guidance)
    self.assertIn("natural-language logic", shared_guidance)

    plan_template = (ROOT / "core/templates/initiative/plan.md").read_text().lower()
    outcome_template = (ROOT / "core/templates/initiative/outcome.md").read_text().lower()
    self.assertIn("user control summary", plan_template)
    self.assertIn("outcome", plan_template)
    self.assertIn("logic", plan_template)
    self.assertIn("control points", plan_template)
    self.assertIn("user control summary", outcome_template)
    self.assertIn("implemented logic", outcome_template)
    self.assertIn("evidence and differences", outcome_template)
```

Change the expected release version in `test_release_manifests_are_version_aligned` from `0.1.1` to `0.1.2`.

- [ ] **Step 2: Run the new tests and verify RED**

Run:

```bash
python3 -m unittest tests.test_contracts.ContractTests.test_plan_and_completion_communication_preserve_user_control tests.test_contracts.ContractTests.test_release_manifests_are_version_aligned -v
```

Expected: both tests fail because the new phrases and version do not exist yet.

- [ ] **Step 3: Implement the minimal canonical communication behavior**

In `core/contracts/communication.md`, add a required section after the default response layers:

```markdown
## Plans and completion

Detailed design plans, implementation plans, scripts, commands, and test procedures are execution artifacts for agents. They remain available, but José is not expected to validate them to retain control.

Whenever planned work is proposed, first give José a concise, self-contained explanation with **outcome, logic, and control points**, in that order. Explain the sequence, conditions, decisions, and failure handling in natural language. The explanation does not require José to read code, scripts, commands, file-by-file tasks, or test syntax.

Whenever planned work finishes, first give José a concise, self-contained explanation with **result, implemented logic, and evidence and differences**, in that order. State what now works, how the actual behavior operates, what was verified, and any meaningful deviation or uncertainty.

Lead with this user-control layer and mention or link the technical artifact second. Keep it short, but never hide a material risk, disagreement, or decision. The Orchestrator provides this translation in coordinated work; a specialist presenting a plan or completion directly follows the same contract.
```

Update the Orchestrator entry in `core/team.json` with a `translate-control` capability that summarizes specialist-owned planned and implemented behavior without changing its meaning. Update the Orchestrator skill and reference contract with the same before/after shapes and the rule that technical artifacts remain agent inputs, not required user reading.

- [ ] **Step 4: Mirror the contract into runtime surfaces and templates**

Update both Orchestrator adapters and shared Codex guidance so coordinated and direct routes enforce the same behavior. Keep their existing model-routing and ownership rules intact.

Add these headings at the top of `core/templates/initiative/plan.md` before technical content:

```markdown
## User control summary

### Outcome

### Logic

### Control points
```

Add these headings at the top of `core/templates/initiative/outcome.md`:

```markdown
## User control summary

### Result

### Implemented logic

### Evidence and differences
```

The remaining technical sections stay unchanged.

- [ ] **Step 5: Document and version the release**

Expand the README communication section to say technical plans remain available for agents, while José receives the outcome and natural-language logic before work and the actual logic/evidence after work. Add a `0.1.2 — 2026-08-15` changelog entry.

Set `version` to `0.1.2` in:

- `.codex-plugin/plugin.json`
- `.claude-plugin/plugin.json`
- `.claude-plugin/marketplace.json`

- [ ] **Step 6: Run focused tests and verify GREEN**

Run:

```bash
python3 -m unittest tests.test_contracts.ContractTests.test_plan_and_completion_communication_preserve_user_control tests.test_contracts.ContractTests.test_release_manifests_are_version_aligned -v
```

Expected: 2 tests pass.

- [ ] **Step 7: Run full repository verification**

Run:

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Expected: validator reports the repository is valid and the complete suite passes with no failures.

- [ ] **Step 8: Self-review and commit**

Inspect `git diff --check`, `git diff --stat`, and the full diff. Confirm that every changed line is in scope, both adapters remain equivalent, and the design/plan documents contain no placeholders or contradictions.

Stage only the listed files and commit:

```bash
git commit -m "Add plain-language plan control"
```

- [ ] **Step 9: Verify the installed runtime**

Install the verified branch with the existing reversible preserve profile:

```bash
python3 scripts/install.py install --platform codex --profile preserve
```

Compare the installed HAF package with the source tree, excluding `.git`, transient Python caches, and installer receipts. Confirm the installed version is `0.1.2` and contains the same communication contract, Orchestrator adapters, templates, and tests.

- [ ] **Step 10: Merge and publish**

Merge the verified feature branch into local `main`, rerun the full validator and test suite on the merged tree, and push `main` to the public GitHub remote without force. Confirm the local and public `main` commit IDs match.
