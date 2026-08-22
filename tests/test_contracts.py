import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROLE_IDS = {
    "orchestrator",
    "product",
    "designer",
    "architect",
    "engineer",
    "qa",
    "reviewer",
    "steward",
    "researcher",
}


class ContractTests(unittest.TestCase):
    def test_team_registry_has_complete_role_contracts(self):
        data = json.loads((ROOT / "core/team.json").read_text())
        roles = {role["id"]: role for role in data["roles"]}
        self.assertEqual(set(roles), ROLE_IDS)
        self.assertFalse(roles["researcher"]["standing"])
        self.assertTrue(all(roles[name]["standing"] for name in ROLE_IDS - {"researcher"}))
        for role in roles.values():
            for field in (
                "purpose",
                "capabilities",
                "owns",
                "does_not_own",
                "outputs",
                "default_model_tier",
            ):
                self.assertTrue(role[field], f"{role['id']} missing {field}")
            self.assertGreaterEqual(len(role["capabilities"]), 5)

    def test_only_two_approved_model_tiers_exist(self):
        data = json.loads((ROOT / "core/model-routing.json").read_text())
        self.assertEqual(set(data["tiers"]), {"standard", "deep"})
        rendered = json.dumps(data).lower()
        self.assertIn("gpt-5.6-terra", rendered)
        self.assertIn("gpt-5.6-sol", rendered)
        self.assertIn('"sonnet"', rendered)
        self.assertIn('"opus"', rendered)
        for forbidden in ("haiku", "luna"):
            self.assertNotIn(f'"model": "{forbidden}"', rendered)

    def test_every_role_has_skill_and_both_agent_adapters(self):
        for role in ROLE_IDS:
            skill_name = "haf" if role == "orchestrator" else f"haf-{role}"
            skill = ROOT / "skills" / skill_name / "SKILL.md"
            codex_agent = ROOT / "adapters/codex/agents" / f"haf-{role}.toml"
            claude_agent = ROOT / "agents" / f"haf-{role}.md"
            self.assertTrue(skill.is_file(), skill)
            self.assertTrue(codex_agent.is_file(), codex_agent)
            self.assertTrue(claude_agent.is_file(), claude_agent)

            frontmatter = skill.read_text().split("---", 2)[1]
            self.assertRegex(frontmatter, rf"(?m)^name: {re.escape(skill_name)}$")
            self.assertRegex(frontmatter, r"(?m)^description: .{20,}$")

            codex_text = codex_agent.read_text()
            self.assertIn(f'name = "haf_{role}"', codex_text)
            self.assertRegex(codex_text, r'(?m)^description = ".+"$')
            self.assertIn("plain language", codex_text.lower())

            claude_text = claude_agent.read_text()
            self.assertIn(f"name: haf-{role}", claude_text)
            self.assertIn("plain language", claude_text.lower())

    def test_systematic_debugging_is_a_selective_engineering_method(self):
        skill = ROOT / "skills/haf-systematic-debugging/SKILL.md"
        interface = ROOT / "skills/haf-systematic-debugging/agents/openai.yaml"
        self.assertTrue(skill.is_file(), skill)
        self.assertTrue(interface.is_file(), interface)

        text = skill.read_text().lower()
        frontmatter = skill.read_text().split("---", 2)[1]
        self.assertRegex(frontmatter, r"(?m)^name: haf-systematic-debugging$")
        self.assertIn("use when", frontmatter.lower())
        for phrase in (
            "failure boundary",
            "falsifiable hypothesis",
            "containment",
            "failed fixes",
            "regression",
        ):
            self.assertIn(phrase, text)

        engineer = (ROOT / "skills/haf-engineer/SKILL.md").read_text()
        self.assertIn("haf-systematic-debugging", engineer)
        self.assertIn("$haf-systematic-debugging", interface.read_text())

    def test_debugging_cases_cover_positive_and_negative_activation(self):
        cases = json.loads((ROOT / "core/debugging-cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        self.assertFalse(by_id["bounded-evidenced-defect"]["activate_systematic_debugging"])
        self.assertEqual(by_id["bounded-evidenced-defect"]["next"], "normal-engineer-workflow")
        self.assertTrue(by_id["parallel-ci-flake"]["activate_systematic_debugging"])
        self.assertEqual(by_id["parallel-ci-flake"]["owner"], "engineer")
        self.assertTrue(by_id["moving-corruption-symptom"]["activate_systematic_debugging"])
        self.assertEqual(by_id["moving-corruption-symptom"]["owner"], "architect")

    def test_release_manifests_are_version_aligned(self):
        expected = "0.2.0"
        codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(codex["version"], expected)
        self.assertEqual(claude["version"], expected)
        self.assertEqual(marketplace["plugins"][0]["version"], expected)

    def test_shared_communication_contract_is_pm_friendly(self):
        text = (ROOT / "core/contracts/communication.md").read_text().lower()
        for phrase in (
            "lead with the outcome",
            "plain language",
            "technical term",
            "do not patronize",
            "material decision",
        ):
            self.assertIn(phrase, text)

    def test_plan_and_completion_communication_preserve_user_control(self):
        def normalized_text(path):
            text = re.sub(r"[*_`]", "", path.read_text().lower())
            return " ".join(text.split())

        communication = normalized_text(ROOT / "core/contracts/communication.md")
        before_instruction = (
            "whenever planned work is proposed, first give the user a concise, "
            "self-contained explanation with outcome, logic, and control points, "
            "in that order."
        )
        completion_instruction = (
            "whenever planned work finishes, first give the user a concise, "
            "self-contained explanation with result, implemented logic, and "
            "evidence and differences, in that order."
        )
        self.assertIn(before_instruction, communication)
        self.assertIn(completion_instruction, communication)
        self.assertLess(
            communication.index(before_instruction),
            communication.index(completion_instruction),
        )
        self.assertIn(
            "the explanation does not require the user to read code, scripts, "
            "commands, file-by-file tasks, or test syntax.",
            communication,
        )
        self.assertIn(
            "lead with this user-control layer and mention or link the technical "
            "artifact second.",
            communication,
        )

        team = json.loads((ROOT / "core/team.json").read_text())
        orchestrator = next(
            role for role in team["roles"] if role["id"] == "orchestrator"
        )
        translate_control = next(
            capability
            for capability in orchestrator["capabilities"]
            if capability["id"] == "translate-control"
        )["description"].lower()
        before_shape = "outcome, logic, and control points"
        completion_shape = "result, implemented logic, and evidence and differences"
        self.assertIn(before_shape, translate_control)
        self.assertIn(completion_shape, translate_control)
        self.assertLess(
            translate_control.index(before_shape),
            translate_control.index(completion_shape),
        )
        self.assertIn("without changing its meaning", translate_control)
        self.assertSetEqual(
            set(orchestrator["does_not_own"]),
            {
                "Product decisions",
                "experience design",
                "architecture",
                "implementation",
                "verification conclusions",
            },
        )

        orchestrator_shapes = {
            ROOT / "skills/haf/SKILL.md": (
                "before planned work starts, translate the specialist-owned plan "
                "into a concise explanation of outcome, logic, and control points, "
                "in that order.",
                "when planned work finishes, lead with result, implemented logic, "
                "and evidence and differences, in that order.",
            ),
            ROOT / "skills/haf/references/orchestrator.md": (
                "before planned work starts, lead with a concise, self-contained "
                "explanation of outcome, logic, and control points, in that order.",
                "when planned work finishes, lead with result, implemented logic, "
                "and evidence and differences, in that order.",
            ),
            ROOT / "agents/haf-orchestrator.md": (
                "before planned work starts, lead with outcome, logic, and control "
                "points in plain language",
                "when it finishes, lead with result, implemented logic, and "
                "evidence and differences",
            ),
            ROOT / "adapters/codex/agents/haf-orchestrator.toml": (
                "before planned work starts, lead with outcome, logic, and control "
                "points in plain language",
                "when it finishes, lead with result, implemented logic, and "
                "evidence and differences",
            ),
        }
        for path, (before_shape, completion_shape) in orchestrator_shapes.items():
            text = normalized_text(path)
            self.assertIn(before_shape, text, path)
            self.assertIn(completion_shape, text, path)
            self.assertLess(text.index(before_shape), text.index(completion_shape), path)

        haf_skill = normalized_text(ROOT / "skills/haf/SKILL.md")
        orchestrator_reference = normalized_text(
            ROOT / "skills/haf/references/orchestrator.md"
        )
        self.assertIn(
            "summarize owned specialist judgment without changing its meaning",
            haf_skill,
        )
        self.assertIn("keep it with the relevant domain owner", haf_skill)
        self.assertIn(
            "never own product, design, architecture, implementation, or "
            "verification judgment",
            orchestrator_reference,
        )
        self.assertIn(
            "summarize specialist-owned judgment without changing its meaning",
            orchestrator_reference,
        )
        self.assertIn(
            "return unresolved material decisions to the relevant owner and the user",
            orchestrator_reference,
        )

        for role in ROLE_IDS - {"orchestrator"}:
            skill = ROOT / "skills" / f"haf-{role}" / "SKILL.md"
            text = normalized_text(skill)
            self.assertRegex(
                text,
                r"follow \[the communication contract\]"
                r"\(\.\./\.\./core/contracts/communication\.md\)",
                skill,
            )
            codex_agent = normalized_text(
                ROOT / "adapters/codex/agents" / f"haf-{role}.toml"
            )
            claude_agent = normalized_text(ROOT / "agents" / f"haf-{role}.md")
            self.assertIn(f"use the $haf-{role} skill", codex_agent, role)
            self.assertIn(f"load the haf-{role} plugin skill", claude_agent, role)

        codex_orchestrator = normalized_text(
            ROOT / "adapters/codex/agents/haf-orchestrator.toml"
        )
        claude_orchestrator = normalized_text(ROOT / "agents/haf-orchestrator.md")
        self.assertIn(
            "never take over product, design, architecture, implementation, or qa judgment",
            codex_orchestrator,
        )
        self.assertIn(
            "never absorb product, design, architecture, implementation, or qa judgment",
            claude_orchestrator,
        )
        for text in (codex_orchestrator, claude_orchestrator):
            self.assertIn("preserve specialist-owned meaning", text)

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

    def test_behavioral_cases_cover_adaptive_depth(self):
        cases = json.loads((ROOT / "core/routing-cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        self.assertEqual(by_id["button-copy"]["artifacts"], [])
        self.assertEqual(by_id["button-copy"]["track"], "micro")
        self.assertEqual(by_id["button-copy"]["roles"], ["engineer"])
        self.assertFalse(by_id["button-copy"]["independent_evidence"])

        bounded_bug = by_id["bounded-bug"]
        self.assertEqual(bounded_bug["roles"], ["engineer"])
        self.assertEqual(bounded_bug["verification"], "focused reproduction and verification")

        auth_change = by_id["authentication-boundary-change"]
        self.assertEqual(auth_change["rigor"], "high")
        self.assertIn("qa", auth_change["roles"])
        self.assertTrue(auth_change["independent_evidence"])
        self.assertTrue(any("security" in item for item in auth_change["evidence"]))

        self.assertIn("architect", by_id["production-migration"]["roles"])
        self.assertEqual(by_id["production-migration"]["rigor"], "high")
        self.assertIn("outcome.md", by_id["prototype-to-production"]["artifacts"])

    def test_slice_continuity_keeps_current_work_coherent_without_a_backlog(self):
        team = json.loads((ROOT / "core/team.json").read_text())
        roles = {role["id"]: role for role in team["roles"]}
        product_slice = next(
            item["description"] for item in roles["product"]["capabilities"]
            if item["id"] == "slice-value"
        ).lower()
        coordinate = next(
            item["description"] for item in roles["orchestrator"]["capabilities"]
            if item["id"] == "coordinate"
        ).lower()
        own_state = next(
            item["description"] for item in roles["orchestrator"]["capabilities"]
            if item["id"] == "own-state"
        ).lower()
        self.assertIn("one current experience-bearing vertical slice", product_slice)
        for risk_slice in ("migration", "reliability", "security"):
            self.assertIn(risk_slice, product_slice)
        self.assertIn("proven supporting work", coordinate)
        self.assertIn("without deciding product scope", coordinate)
        self.assertIn("later candidates", own_state)

        product = (ROOT / "skills/haf-product/references/product.md").read_text().lower()
        self.assertIn("possible future scale, a generic platform, or cleanup preference", product)
        self.assertIn("current-slice change", product)
        self.assertIn("later candidates are not accepted scope or a separate backlog", product)

        orchestrator = (ROOT / "skills/haf/references/orchestrator.md").read_text().lower()
        self.assertIn("do not create speculative platform work", orchestrator)
        self.assertIn("route an unrelated new idea to product", orchestrator)

        state_template = (ROOT / "core/templates/initiative/STATE.md").read_text().lower()
        plan_template = (ROOT / "core/templates/initiative/plan.md").read_text().lower()
        for phrase in ("current-slice consumer", "evidence", "owner", "done or stop signal"):
            self.assertIn(phrase, state_template)
            self.assertIn(phrase, plan_template)

    def test_reference_first_design_evolves_only_with_promotion_evidence(self):
        designer = (ROOT / "skills/haf-designer/references/designer.md").read_text().lower()
        self.assertIn("conditional reference experience", designer)
        self.assertIn("second real use, committed near-term consumer, or required shared constraint", designer)
        self.assertIn("do not redesign unrelated screens or create a universal system", designer)

        system_template = (ROOT / "core/templates/project/design/system.md").read_text().lower()
        tokens_template = (ROOT / "core/templates/project/design/tokens.md").read_text().lower()
        self.assertIn("candidate reuse evidence", system_template)
        self.assertIn("accepted semantic and reuse evidence", tokens_template)

    def test_slice_calibration_avoids_ceremony_and_generic_backlogs(self):
        cases = {case["id"]: case for case in json.loads((ROOT / "core/routing-cases.json").read_text())["cases"]}
        self.assertEqual(cases["button-copy"]["artifacts"], [])
        self.assertEqual(cases["button-copy"]["roles"], ["engineer"])
        self.assertEqual(cases["unrelated-idea-mid-slice"]["artifacts"], [])
        self.assertEqual(cases["unrelated-idea-mid-slice"]["track"], "direct")
        self.assertIn("later candidate", cases["unrelated-idea-mid-slice"]["disposition"])
        self.assertEqual(cases["first-ui-reference-experience"]["rigor"], "light")
        self.assertEqual(
            cases["first-ui-reference-experience"]["roles"],
            ["product", "designer", "engineer"],
        )

        self.assertSetEqual(
            {case.get("risk_slice") for case in cases.values() if case.get("risk_slice")},
            {"migration", "reliability", "security"},
        )
        for case_id in (
            "production-migration",
            "authentication-boundary-change",
            "health-review",
        ):
            self.assertNotIn("designer", cases[case_id]["roles"])

        manifest = (ROOT / "core/templates/initiative/MANIFEST.md").read_text().lower()
        plan = (ROOT / "core/templates/initiative/plan.md").read_text().lower()
        haf_skill = (ROOT / "skills/haf/SKILL.md").read_text().lower()
        self.assertIn("product definitions remain canonical in `product.md`", manifest)
        self.assertNotIn("later slices", plan)
        self.assertIn("link product-owned shallow later candidates instead of restating them", haf_skill)

        for path in (
            ROOT / "core/templates/initiative/MANIFEST.md",
            ROOT / "core/templates/initiative/STATE.md",
            ROOT / "core/templates/initiative/product.md",
        ):
            self.assertNotIn("## ideas backlog", path.read_text().lower(), path)

    def test_product_modes_make_prototypes_faster_without_taxing_direct_work(self):
        modes = (ROOT / "core/contracts/product-modes.md").read_text().lower()
        for phrase in (
            "normally finishes direct with no artifact",
            "one user, one meaningful action, and one observable outcome",
            "fixed time and variable scope",
            "30–60 minutes",
            "roughly two-hour iteration appetite",
            "no more than one handoff before the first visible result",
            "not delivery guarantees or mandatory metadata fields",
            "do not require product → designer → engineer sequencing",
            "a prototype never becomes production implicitly",
        ):
            self.assertIn(phrase, modes)

        cases = {
            case["id"]: case
            for case in json.loads(
                (ROOT / "core/routing-cases.json").read_text()
            )["cases"]
        }
        exploration = cases["exploration-question"]
        self.assertEqual(exploration["mode"], "exploration")
        self.assertEqual(exploration["track"], "direct")
        self.assertEqual(exploration["artifacts"], [])
        self.assertFalse(exploration["prototype_controls"])
        self.assertFalse(exploration["ai_profile"])

        accepted = cases["prototype-accepted-behavior"]
        self.assertEqual(accepted["roles"], ["engineer"])
        self.assertEqual(accepted["artifacts"], [])
        self.assertEqual(accepted["rigor"], "light")

        prototype = cases["new-prototype"]
        self.assertEqual(prototype["max_handoffs_before_visible"], 1)
        self.assertIn("configurable default", prototype["appetite"])
        self.assertIn("configurable default", prototype["first_visible"])
        self.assertIn("uncertainty", prototype["routing"])

        promotion = cases["bounded-prototype-promotion"]
        self.assertEqual(promotion["mode"], "production")
        self.assertEqual(promotion["track"], "standard")
        self.assertNotIn("MANIFEST.md", promotion["artifacts"])
        self.assertIn("without automatically creating an Initiative", promotion["promotion"])

        codex_guidance = (ROOT / "adapters/codex/AGENTS.fragment.md").read_text().lower()
        self.assertIn("exploration normally stays direct and artifact-free", codex_guidance)
        self.assertIn("appetite and a first-visible checkpoint only when", codex_guidance)
        self.assertIn("reduce scope before adding ceremony", codex_guidance)

    def test_ai_product_contract_is_conditional_evaluated_and_authority_bounded(self):
        ai = (ROOT / "core/contracts/ai-products.md").read_text().lower()
        for phrase in (
            "activate this contract only when ai behavior is central",
            "it does not create an ai teammate",
            "single call",
            "prompt chain",
            "parallel sectioning",
            "routing",
            "single agent with tools",
            "orchestrator with workers",
            "evaluator–optimizer",
            "start with the simplest credible baseline",
            "ai output is an untrusted proposal",
            "ordinary software owns which actions exist and whether they execute",
            "ai execution contract",
            "contract-surface and earned-complexity test",
            "deterministic contracts",
            "provider integration",
            "live-model capability",
            "product or domain judgment",
            "mocks prove plumbing",
            "makes the run **invalid**",
            "six to ten cases are a useful starting calibration range, not a universal threshold",
        ):
            self.assertIn(phrase, ai)

        team = json.loads((ROOT / "core/team.json").read_text())
        self.assertNotIn("ai", {role["id"] for role in team["roles"]})
        self.assertFalse((ROOT / "core/templates/initiative/ai-system.md").exists())

        codex_guidance = (ROOT / "adapters/codex/AGENTS.fragment.md").read_text().lower()
        self.assertIn("conditional ai product development contract", codex_guidance)
        self.assertIn("do not add an ai teammate or mandatory ai artifact system", codex_guidance)

        cases = {
            case["id"]: case
            for case in json.loads(
                (ROOT / "core/routing-cases.json").read_text()
            )["cases"]
        }
        bounded_ai = cases["ai-output-prototype"]
        self.assertEqual(bounded_ai["roles"], ["product", "engineer"])
        self.assertTrue(bounded_ai["ai_profile"])
        self.assertIn("required", bounded_ai["live_model"])

        state_agent = cases["ai-state-changing-agent"]
        self.assertIn("deterministic software validates and executes", state_agent["authority"])
        self.assertIn("single agent", state_agent["architecture"])

        report = cases["ai-report-workflow"]
        self.assertIn("sequential only for true dependencies", report["architecture"])
        self.assertIn("parallel independent analyses", report["architecture"])
        self.assertIn("each added call", report["complexity_gate"])

    def test_ai_ownership_extends_existing_roles_and_current_truth(self):
        role_contracts = {
            "product": "capability claim",
            "designer": "verify, correct, accept, reject, retry, undo",
            "architect": "do not equate multiple calls with multiple agents",
            "engineer": "keep deterministic authority",
            "qa": "four lanes",
            "reviewer": "unearned stages or agents",
            "steward": "cost per successful outcome",
        }
        for role, phrase in role_contracts.items():
            text = (
                ROOT / f"skills/haf-{role}/references/{role}.md"
            ).read_text().lower()
            self.assertIn("ai product development", text, role)
            self.assertIn(phrase, text, role)

        artifacts = (ROOT / "core/contracts/artifacts.md").read_text().lower()
        self.assertIn("optional map for several meaningful ai capabilities", artifacts)
        self.assertIn("do not create a parallel ai artifact merely because ai is present", artifacts)
        self.assertIn("executable prompts", artifacts)

        project_knowledge = (ROOT / "docs/project-knowledge.md").read_text().lower()
        self.assertIn("a single bounded ai capability should use the existing owner artifacts", project_knowledge)
        self.assertIn("ai presence alone does not make every file necessary", project_knowledge)

    def test_engineer_contract_keeps_review_and_git_safeguards_proportional(self):
        text = (ROOT / "skills/haf-engineer/references/engineer.md").read_text().lower()
        for phrase in (
            "verify feedback against code, accepted intent, and platform constraints",
            "implement supported findings",
            "push back with evidence",
            "route material conflicts",
            "isolation only when collision, parallel, or branch risk justifies it",
            "verify the actual tree before merge or push",
            "no force-push or destructive cleanup without authority",
            "mandatory review for trivial changes",
        ):
            self.assertIn(phrase, text)

    def test_distribution_has_no_legacy_superpowers_execution_artifacts(self):
        self.assertFalse((ROOT / "docs/superpowers").exists())
        runtime_roots = [ROOT / name for name in ("core", "skills", "agents", "adapters")]
        for runtime_root in runtime_roots:
            for path in runtime_root.rglob("*"):
                if path.is_file() and path.suffix in {".md", ".json", ".toml", ".py", ".yaml"}:
                    self.assertNotIn("superpowers", path.read_text(errors="replace").lower(), path)


if __name__ == "__main__":
    unittest.main()
