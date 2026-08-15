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
        expected = "0.1.2"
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

    def test_behavioral_cases_cover_adaptive_depth(self):
        cases = json.loads((ROOT / "core/routing-cases.json").read_text())["cases"]
        by_id = {case["id"]: case for case in cases}
        self.assertEqual(by_id["button-copy"]["artifacts"], [])
        self.assertEqual(by_id["button-copy"]["track"], "micro")
        self.assertIn("architect", by_id["production-migration"]["roles"])
        self.assertEqual(by_id["production-migration"]["rigor"], "high")
        self.assertIn("outcome.md", by_id["prototype-to-production"]["artifacts"])


if __name__ == "__main__":
    unittest.main()
