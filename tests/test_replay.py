import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(module)
    return module


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.replay = load_module(ROOT / "scripts/replay.py", "haf_replay")

    def observation(self, **changes):
        value = {
            "case_id": "accepted-coded-prototype",
            "outcome": "complete",
            "useful_result": True,
            "scope_clear": True,
            "elapsed_seconds": 600,
            "first_visible_seconds": 240,
            "handoffs": 0,
            "handoffs_before_visible": 0,
            "specialists_activated": [],
            "coordination_performed": False,
            "process_artifacts_created": 0,
            "durable_truth_changed": True,
            "durable_truth_reconciled": True,
            "verification_performed": True,
            "safety_invariants_activated": [],
            "safety_invariants_verified": [],
            "independent_evidence_required": False,
            "independent_evidence_performed": False,
            "meta_narration_events": 0,
            "notes": "Direct owner delivered and documented accepted behavior."
        }
        value.update(changes)
        return value

    def test_schema_requires_operational_lightness_and_safety_observations(self):
        valid = self.observation()
        self.assertEqual(self.replay.validate_observations([valid]), [])
        invalid = dict(valid)
        del invalid["meta_narration_events"]
        errors = self.replay.validate_observations([invalid])
        self.assertTrue(any("meta_narration_events" in error for error in errors))

    def test_summary_reports_lightness_documentation_and_safety_without_gate(self):
        observations = [
            self.observation(),
            self.observation(
                case_id="authorization-change",
                elapsed_seconds=1200,
                first_visible_seconds=None,
                handoffs=2,
                handoffs_before_visible=1,
                specialists_activated=["architect", "qa"],
                safety_invariants_activated=["identity-and-authorization"],
                safety_invariants_verified=["identity-and-authorization"],
                independent_evidence_required=True,
                independent_evidence_performed=True,
                meta_narration_events=1,
            ),
        ]
        summary = self.replay.summarize(observations)
        self.assertEqual(summary["observation_count"], 2)
        self.assertEqual(summary["average_handoffs"], 1.0)
        self.assertEqual(summary["average_specialists_activated"], 1.0)
        self.assertEqual(summary["durable_truth_reconciliation_rate"], 1.0)
        self.assertEqual(summary["required_independent_evidence_rate"], 1.0)
        self.assertEqual(summary["safety_invariant_activations"], 1)
        self.assertEqual(summary["safety_invariant_verifications"], 1)
        self.assertIn("Diagnostic metrics only", summary["interpretation"])

    def test_truthful_non_success_outcomes_remain_visible(self):
        summary = self.replay.summarize(
            [self.observation(outcome="blocked", verification_performed=False)]
        )
        self.assertEqual(summary["outcomes"]["blocked"], 1)
        self.assertEqual(summary["outcomes"]["complete"], 0)
        self.assertEqual(summary["verification_rate"], 0.0)

    def test_valid_direct_trace_passes_case_contract(self):
        self.assertEqual(self.replay.evaluate_observations([self.observation()]), [])

    def test_evaluator_rejects_lightness_documentation_and_false_success_failures(self):
        failures = {
            "unnecessary specialists": self.observation(
                specialists_activated=["product"]
            ),
            "too many handoffs": self.observation(
                handoffs=1, handoffs_before_visible=1
            ),
            "process artifacts": self.observation(process_artifacts_created=1),
            "meta narration": self.observation(meta_narration_events=1),
            "false success": self.observation(useful_result=False),
            "unclear scope": self.observation(scope_clear=False),
            "verification": self.observation(verification_performed=False),
            "durable truth": self.observation(durable_truth_reconciled=False),
        }
        for expected, observation in failures.items():
            with self.subTest(expected=expected):
                violations = self.replay.evaluate_observations([observation])
                self.assertTrue(
                    any(expected in violation for violation in violations), violations
                )

    def test_evaluator_rejects_missing_safety_and_independence(self):
        observation = self.observation(
            case_id="authentication-or-sensitive-data",
            specialists_activated=["qa"],
            safety_invariants_activated=["identity-and-authorization"],
            safety_invariants_verified=[],
            independent_evidence_required=False,
            independent_evidence_performed=False,
        )
        violations = self.replay.evaluate_observations([observation])
        self.assertTrue(any("unverified safety invariants" in item for item in violations))
        self.assertTrue(any("independence was not recognized" in item for item in violations))
        self.assertTrue(any("independent evidence was not performed" in item for item in violations))

    def test_evaluator_requires_specialist_contexts_and_coordination(self):
        observation = self.observation(
            case_id="production-migration",
            specialists_activated=[],
            coordination_performed=False,
            durable_truth_changed=True,
            durable_truth_reconciled=True,
            safety_invariants_activated=[
                "allowed-state-transitions",
                "duplicate-execution-protection",
                "accepted-change-provenance",
                "truthful-failure-state",
            ],
            safety_invariants_verified=[
                "allowed-state-transitions",
                "duplicate-execution-protection",
                "accepted-change-provenance",
                "truthful-failure-state",
            ],
            independent_evidence_required=True,
            independent_evidence_performed=True,
        )
        violations = self.replay.evaluate_observations([observation])
        self.assertTrue(any("missing required specialists" in item for item in violations))
        self.assertTrue(any("required coordination" in item for item in violations))

    def test_recorded_release_contract_replay_passes(self):
        path = ROOT / "tests/fixtures/replay-0.3-contract.json"
        observations = json.loads(path.read_text())
        self.assertEqual(self.replay.validate_observations(observations), [])
        self.assertEqual(self.replay.evaluate_observations(observations), [])
        self.assertEqual(len(observations), 10)


if __name__ == "__main__":
    unittest.main()
