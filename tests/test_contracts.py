import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROLE_IDS = {
    "orchestrator", "product", "designer", "architect", "engineer",
    "qa", "reviewer", "steward", "researcher",
}
SAFETY_IDS = {
    "identity-and-authorization",
    "sensitive-data-boundary",
    "proposal-acceptance-separation",
    "allowed-state-transitions",
    "deterministic-authority",
    "duplicate-execution-protection",
    "consequence-confirmation",
    "bounded-actions-and-spend",
    "accepted-change-provenance",
    "truthful-failure-state",
}


class ContractTests(unittest.TestCase):
    def test_team_registry_defaults_to_direct_owner_and_keeps_all_roles(self):
        data = json.loads((ROOT / "core/team.json").read_text())
        self.assertEqual(data["schema_version"], 2)
        self.assertEqual(data["default_execution"]["topology"], "direct-owner")
        self.assertFalse(data["default_execution"]["routine_user_narration"])
        roles = {role["id"]: role for role in data["roles"]}
        self.assertEqual(set(roles), ROLE_IDS)
        for role in roles.values():
            for field in ("purpose", "activate_when", "capabilities", "owns", "does_not_own", "outputs"):
                self.assertTrue(role[field], f"{role['id']} missing {field}")
            self.assertNotIn("default_model_tier", role)
            self.assertNotIn("standing", role)
        self.assertIn("work-directly", {item["id"] for item in roles["orchestrator"]["capabilities"]})

    def test_direct_work_contract_has_six_lenses_and_narrow_activation(self):
        text = (ROOT / "core/contracts/direct-work.md").read_text().lower()
        for lens in ("product", "experience", "architecture", "engineering", "quality", "documentation"):
            self.assertRegex(text, rf"\*\*{lens}:\*\*")
        for trigger in (
            "unresolved consequential domain judgment",
            "independent qa or review",
            "clean, bounded parallel task",
            "several owners",
        ):
            self.assertIn(trigger, text)
        self.assertIn("**direct owner** is an execution topology, not a new role", text)
        self.assertIn("do not create documents that only record routing", text)

    def test_safety_mapping_has_exact_ids_fields_and_independence(self):
        data = json.loads((ROOT / "core/safety-invariants.json").read_text())
        invariants = {item["id"]: item for item in data["invariants"]}
        self.assertEqual(set(invariants), SAFETY_IDS)
        expected_fields = {
            "id", "activating_boundary", "invariant", "deterministic_enforcement",
            "responsibility_lenses", "expected_evidence", "independent_evidence_required",
        }
        for item in invariants.values():
            self.assertEqual(set(item), expected_fields)
            self.assertTrue(item["deterministic_enforcement"])
            self.assertTrue(item["expected_evidence"])
        for invariant_id in (
            "identity-and-authorization", "sensitive-data-boundary",
            "deterministic-authority", "duplicate-execution-protection",
            "consequence-confirmation",
        ):
            self.assertTrue(invariants[invariant_id]["independent_evidence_required"])

    def test_safety_kernel_covers_counter_invariants(self):
        text = (ROOT / "core/contracts/safety-kernel.md").read_text().lower()
        for phrase in (
            "identity and authorization", "sensitive data", "proposal versus acceptance",
            "allowed transitions", "deterministic authority", "duplicate execution",
            "consequence confirmation", "bounded actions", "provenance", "truthful failure",
            "secrets", "turn, retry, time, token, and spend limits",
        ):
            self.assertIn(phrase, text)

    def test_model_routing_inherits_and_escalates_by_consequence(self):
        data = json.loads((ROOT / "core/model-routing.json").read_text())
        self.assertEqual(data["default"], {"selection": "inherit", "reasoning": "standard"})
        self.assertEqual(set(data["tiers"]), {"standard", "deep"})
        self.assertNotIn("role_defaults", data)
        self.assertIn("consequence", data["policy"].lower())
        for path in (ROOT / "agents").glob("haf-*.md"):
            frontmatter = path.read_text().split("---", 2)[1]
            self.assertRegex(frontmatter, r"(?m)^model: inherit$")
            self.assertNotRegex(frontmatter, r"(?m)^effort:")

    def test_every_role_has_lazy_skill_and_equivalent_adapters(self):
        for role in ROLE_IDS:
            skill_name = "haf" if role == "orchestrator" else f"haf-{role}"
            skill = ROOT / "skills" / skill_name / "SKILL.md"
            codex = ROOT / "adapters/codex/agents" / f"haf-{role}.toml"
            claude = ROOT / "agents" / f"haf-{role}.md"
            self.assertTrue(skill.is_file(), skill)
            self.assertTrue(codex.is_file(), codex)
            self.assertTrue(claude.is_file(), claude)
            self.assertIn("plain language", codex.read_text().lower())
            self.assertIn("plain language", claude.read_text().lower())
            if role != "orchestrator":
                self.assertIn("safety kernel", skill.read_text().lower())
                self.assertIn("safety kernel", codex.read_text().lower())
                self.assertIn("safety kernel", claude.read_text().lower())
        for path in (ROOT / "skills").glob("*/SKILL.md"):
            frontmatter = path.read_text().split("---", 2)[1]
            self.assertRegex(frontmatter, rf"(?m)^name: {re.escape(path.parent.name)}$")

    def test_orchestrator_is_compatible_but_direct_on_bounded_work(self):
        files = (
            ROOT / "skills/haf/SKILL.md",
            ROOT / "skills/haf/references/orchestrator.md",
            ROOT / "agents/haf-orchestrator.md",
            ROOT / "adapters/codex/agents/haf-orchestrator.toml",
        )
        for path in files:
            text = path.read_text().lower()
            self.assertIn("bounded", text, path)
            self.assertIn("direct", text, path)
            self.assertIn("coordinate", text, path)
        self.assertEqual(json.loads((ROOT / "settings.json").read_text())["agent"], "haf-orchestrator")

    def test_routing_cases_keep_routine_work_light_and_risky_work_independent(self):
        data = json.loads((ROOT / "core/routing-cases.json").read_text())
        self.assertEqual(data["schema_version"], 3)
        cases = {item["id"]: item for item in data["cases"]}
        for case in cases.values():
            self.assertTrue(
                set(case["required_specialists"]).issubset(case["allowed_specialists"])
            )
        for case_id in ("brainstorm", "bounded-product-answer", "accepted-button-label", "accepted-coded-prototype", "accepted-production-feature", "bounded-bug"):
            case = cases[case_id]
            self.assertEqual(case["topology"], "direct-owner")
            self.assertEqual(case["allowed_specialists"], [])
            self.assertEqual(case["max_process_artifacts"], 0)
            self.assertFalse(case["user_meta_narration_allowed"])
        for case_id in (
            "authentication-or-sensitive-data", "money-or-purchase", "production-migration", "state-changing-ai",
        ):
            self.assertTrue(cases[case_id]["independent_evidence_required"])
            self.assertTrue(cases[case_id]["allowed_specialists"])
        required_cases = {
            "new-ui-prototype", "cross-session-prototype", "ai-output-prototype",
            "bounded-designer-deliverable", "recurring-health-problem",
        }
        self.assertTrue(required_cases.issubset(cases))

    def test_routine_communication_and_global_guidance_do_not_force_haf_narration(self):
        communication = (ROOT / "core/contracts/communication.md").read_text().lower()
        guidance = (ROOT / "adapters/codex/AGENTS.fragment.md").read_text().lower()
        self.assertIn("for routine bounded work", communication)
        self.assertIn("not mandatory headings", communication)
        self.assertIn("use haf's direct-owner behavior natively", guidance)
        self.assertIn("routine bounded work needs no haf announcement or skill hop", guidance)

    def test_ai_contract_preserves_four_lanes_and_limits_sentinel_claims(self):
        text = (ROOT / "core/contracts/ai-products.md").read_text().lower()
        for phrase in (
            "deterministic contracts", "provider integration", "live-model capability",
            "product or domain judgment", "cannot establish reliability",
            "general quality", "product value", "safety kernel",
        ):
            self.assertIn(phrase, text)

    def test_documentation_is_continuous_but_progressive(self):
        artifacts = (ROOT / "core/contracts/artifacts.md").read_text().lower()
        direct = (ROOT / "core/contracts/direct-work.md").read_text().lower()
        for phrase in ("init-project` creates only `project.md", "prefer one `work.md`", "legacy initiative"):
            self.assertIn(phrase, artifacts)
        self.assertIn("update canonical product, experience, architecture", direct)
        self.assertTrue((ROOT / "core/templates/initiative/WORK.md").is_file())

    def test_interface_construction_is_reuse_first_and_stack_neutral(self):
        contract_path = ROOT / "core/contracts/interface-construction.md"
        self.assertTrue(contract_path.is_file())
        text = contract_path.read_text().lower()
        for phrase in (
            "existing feature or page patterns",
            "existing domain or product components",
            "existing shared interface components",
            "semantic tokens or supported variants",
            "approved platform or accessible primitive",
            "approved registry or component source",
            "a custom implementation only when",
            "keyboard navigation, focus management",
            "second real use",
            "haf core remains stack-neutral",
        ):
            self.assertIn(phrase, text)
        for stack_name in ("shadcn", "base ui", "radix", "react aria"):
            self.assertNotIn(stack_name, text)

        linked_files = (
            ROOT / "core/contracts/direct-work.md",
            ROOT / "skills/haf/SKILL.md",
            ROOT / "skills/haf-designer/SKILL.md",
            ROOT / "skills/haf-engineer/SKILL.md",
        )
        for path in linked_files:
            self.assertIn("interface construction", path.read_text().lower(), path)

        design = (ROOT / "core/templates/project/design/system.md").read_text().lower()
        engineering = (ROOT / "core/templates/project/engineering/conventions.md").read_text().lower()
        self.assertIn("sourcing and extension policy", design)
        self.assertIn("interface implementation", engineering)

    def test_product_mode_track_and_rigor_are_optional_advanced_controls(self):
        modes = (ROOT / "core/contracts/product-modes.md").read_text().lower()
        track = (ROOT / "core/contracts/track-rigor.md").read_text().lower()
        self.assertIn("not mandatory intake metadata", modes)
        self.assertIn("optional advanced/internal compatibility vocabulary", track)
        self.assertIn("never write track, rigor, or product mode", track)

    def test_systematic_debugging_remains_selective(self):
        text = (ROOT / "skills/haf-systematic-debugging/SKILL.md").read_text().lower()
        for phrase in ("failure boundary", "falsifiable hypothesis", "containment", "failed fixes", "regression"):
            self.assertIn(phrase, text)
        cases = json.loads((ROOT / "core/debugging-cases.json").read_text())["cases"]
        self.assertEqual({item["activate_systematic_debugging"] for item in cases}, {False, True})

    def test_release_manifests_are_030(self):
        expected = "0.3.0"
        self.assertEqual(json.loads((ROOT / ".codex-plugin/plugin.json").read_text())["version"], expected)
        self.assertEqual(json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["version"], expected)
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(marketplace["plugins"][0]["version"], expected)

    def test_distribution_has_no_legacy_superpowers_or_machine_paths(self):
        for base in (ROOT / "core", ROOT / "skills", ROOT / "agents", ROOT / "adapters"):
            for path in base.rglob("*"):
                if path.is_file() and path.suffix in {".md", ".json", ".toml", ".py", ".yaml"}:
                    text = path.read_text(errors="replace")
                    self.assertNotIn("superpowers", text.lower(), path)
                    self.assertNotIn("/Users/", text, path)


if __name__ == "__main__":
    unittest.main()
