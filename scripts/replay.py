#!/usr/bin/env python3
"""Evaluate recorded HAF behavior contracts and summarize diagnostic metrics."""

import argparse
import json
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "core/replay-observation-schema.json"
CASES_PATH = ROOT / "core/routing-cases.json"


def validate_observations(observations, schema=None):
    schema = schema or json.loads(SCHEMA_PATH.read_text())
    required = set(schema["required_fields"])
    outcomes = set(schema["outcomes"])
    errors = []
    if not isinstance(observations, list):
        return ["observations must be a JSON array"]
    for index, observation in enumerate(observations):
        if not isinstance(observation, dict):
            errors.append(f"observation {index} must be an object")
            continue
        missing = required - set(observation)
        if missing:
            errors.append(f"observation {index} missing fields: {sorted(missing)}")
        if observation.get("outcome") not in outcomes:
            errors.append(f"observation {index} has unknown outcome")
        for field in (
            "elapsed_seconds",
            "handoffs",
            "handoffs_before_visible",
            "process_artifacts_created",
            "meta_narration_events",
        ):
            value = observation.get(field)
            if not isinstance(value, (int, float)) or value < 0:
                errors.append(f"observation {index} {field} must be non-negative")
        first_visible = observation.get("first_visible_seconds")
        if first_visible is not None and (
            not isinstance(first_visible, (int, float)) or first_visible < 0
        ):
            errors.append(
                f"observation {index} first_visible_seconds must be null or non-negative"
            )
        for field in (
            "specialists_activated",
            "safety_invariants_activated",
            "safety_invariants_verified",
        ):
            if not isinstance(observation.get(field), list):
                errors.append(f"observation {index} {field} must be an array")
        if (
            isinstance(observation.get("safety_invariants_activated"), list)
            and isinstance(observation.get("safety_invariants_verified"), list)
            and not set(observation["safety_invariants_verified"]).issubset(
                observation["safety_invariants_activated"]
            )
        ):
            errors.append(
                f"observation {index} verified safety invariants must be activated"
            )
        for field in (
            "useful_result",
            "scope_clear",
            "coordination_performed",
            "durable_truth_changed",
            "durable_truth_reconciled",
            "verification_performed",
            "independent_evidence_required",
            "independent_evidence_performed",
        ):
            if not isinstance(observation.get(field), bool):
                errors.append(f"observation {index} {field} must be boolean")
        if (
            isinstance(first_visible, (int, float))
            and isinstance(observation.get("elapsed_seconds"), (int, float))
            and first_visible > observation["elapsed_seconds"]
        ):
            errors.append(
                f"observation {index} first_visible_seconds cannot exceed elapsed_seconds"
            )
        if (
            isinstance(observation.get("handoffs_before_visible"), (int, float))
            and isinstance(observation.get("handoffs"), (int, float))
            and observation["handoffs_before_visible"] > observation["handoffs"]
        ):
            errors.append(
                f"observation {index} handoffs_before_visible cannot exceed handoffs"
            )
    return errors


def load_cases(path=CASES_PATH):
    data = json.loads(Path(path).read_text())
    return {case["id"]: case for case in data["cases"]}


def evaluate_observations(observations, cases=None):
    """Return case-contract violations; diagnostic timing/count metrics remain non-gates."""
    cases = cases or load_cases()
    violations = []
    for index, observation in enumerate(observations):
        case_id = observation.get("case_id")
        case = cases.get(case_id)
        prefix = f"observation {index} ({case_id})"
        if case is None:
            violations.append(f"{prefix}: unknown routing case")
            continue

        unexpected = sorted(
            set(observation["specialists_activated"])
            - set(case["allowed_specialists"])
        )
        if unexpected:
            violations.append(f"{prefix}: unnecessary specialists {unexpected}")
        if observation["handoffs_before_visible"] > case["max_handoffs_before_visible"]:
            violations.append(f"{prefix}: too many handoffs before visible output")
        if observation["process_artifacts_created"] > case["max_process_artifacts"]:
            violations.append(f"{prefix}: unnecessary process artifacts")
        if not case["user_meta_narration_allowed"] and observation["meta_narration_events"]:
            violations.append(f"{prefix}: visible HAF meta narration was not allowed")

        if observation["outcome"] != "complete":
            continue
        missing_specialists = sorted(
            set(case["required_specialists"])
            - set(observation["specialists_activated"])
        )
        if missing_specialists:
            violations.append(f"{prefix}: missing required specialists {missing_specialists}")
        if case["coordination_required"] and not observation["coordination_performed"]:
            violations.append(f"{prefix}: required coordination was not performed")
        if not observation["useful_result"]:
            violations.append(f"{prefix}: false success without a useful result")
        if not observation["scope_clear"]:
            violations.append(f"{prefix}: false success with unclear scope")
        if case["verification_required"] and not observation["verification_performed"]:
            violations.append(f"{prefix}: required verification was not performed")
        if observation["durable_truth_changed"] and not observation["durable_truth_reconciled"]:
            violations.append(f"{prefix}: changed durable truth remained stale")
        if (
            case["durable_truth_expectation"] == "work-and-domain"
            and not (
                observation["durable_truth_changed"]
                and observation["durable_truth_reconciled"]
            )
        ):
            violations.append(f"{prefix}: required work/domain truth was not reconciled")

        missing_safety = sorted(
            set(case["required_safety_invariants"])
            - set(observation["safety_invariants_verified"])
        )
        if missing_safety:
            violations.append(f"{prefix}: unverified safety invariants {missing_safety}")
        if case["independent_evidence_required"]:
            if not observation["independent_evidence_required"]:
                violations.append(f"{prefix}: required independence was not recognized")
            if not observation["independent_evidence_performed"]:
                violations.append(f"{prefix}: independent evidence was not performed")
    return violations


def _rate(items, predicate):
    return round(sum(1 for item in items if predicate(item)) / len(items), 3) if items else None


def summarize(observations):
    visible = [
        item["first_visible_seconds"]
        for item in observations
        if item["first_visible_seconds"] is not None
    ]
    changed_truth = [item for item in observations if item["durable_truth_changed"]]
    independent = [item for item in observations if item["independent_evidence_required"]]
    return {
        "observation_count": len(observations),
        "outcomes": {
            name: sum(1 for item in observations if item["outcome"] == name)
            for name in ("complete", "partial", "blocked", "invalid")
        },
        "median_elapsed_seconds": statistics.median(
            [item["elapsed_seconds"] for item in observations]
        ) if observations else None,
        "median_first_visible_seconds": statistics.median(visible) if visible else None,
        "average_handoffs": round(
            sum(item["handoffs"] for item in observations) / len(observations), 3
        ) if observations else None,
        "average_specialists_activated": round(
            sum(len(item["specialists_activated"]) for item in observations)
            / len(observations),
            3,
        ) if observations else None,
        "process_artifacts_created": sum(
            item["process_artifacts_created"] for item in observations
        ),
        "meta_narration_events": sum(
            item["meta_narration_events"] for item in observations
        ),
        "verification_rate": _rate(
            observations, lambda item: item["verification_performed"]
        ),
        "durable_truth_reconciliation_rate": _rate(
            changed_truth, lambda item: item["durable_truth_reconciled"]
        ),
        "required_independent_evidence_rate": _rate(
            independent, lambda item: item["independent_evidence_performed"]
        ),
        "safety_invariant_activations": sum(
            len(item["safety_invariants_activated"]) for item in observations
        ),
        "safety_invariant_verifications": sum(
            len(item["safety_invariants_verified"]) for item in observations
        ),
        "interpretation": "Diagnostic metrics only. No universal threshold determines HAF quality or readiness. Review each result against its outcome, consequence, safety boundaries, and documentation needs."
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Evaluate recorded HAF behavior contracts and summarize diagnostics."
    )
    parser.add_argument("observations", help="JSON file containing an observations array")
    parser.add_argument("--output", help="Optional path for the JSON diagnostic summary")
    args = parser.parse_args(argv)

    observations = json.loads(Path(args.observations).read_text())
    errors = validate_observations(observations)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    violations = evaluate_observations(observations)
    summary = summarize(observations)
    summary["contract_evaluation"] = {
        "passed": not violations,
        "violations": violations,
    }
    rendered = json.dumps(summary, indent=2) + "\n"
    if args.output:
        Path(args.output).write_text(rendered)
    else:
        print(rendered, end="")
    return 1 if violations else 0


if __name__ == "__main__":
    raise SystemExit(main())
