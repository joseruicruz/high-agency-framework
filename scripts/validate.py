#!/usr/bin/env python3
"""Deterministic repository validation for HAF."""

import json
import re
from pathlib import Path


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


def _json(path, errors):
    try:
        return json.loads(path.read_text())
    except Exception as exc:
        errors.append(f"{path}: invalid JSON: {exc}")
        return {}


def _frontmatter(path, errors):
    text = path.read_text()
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        errors.append(f"{path}: missing YAML frontmatter")
        return {}
    raw = text.split("---", 2)[1]
    values = {}
    for line in raw.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip()
    return values


def validate(root):
    root = Path(root).resolve()
    errors = []
    codex_manifest = _json(root / ".codex-plugin/plugin.json", errors)
    claude_manifest = _json(root / ".claude-plugin/plugin.json", errors)
    if codex_manifest.get("name") != "high-agency-framework":
        errors.append("Codex manifest name is incorrect")
    if codex_manifest.get("version") != claude_manifest.get("version"):
        errors.append("Codex and Claude manifest versions differ")

    team = _json(root / "core/team.json", errors)
    if team.get("schema_version") != 2:
        errors.append("team registry must use schema version 2")
    if team.get("default_execution", {}).get("topology") != "direct-owner":
        errors.append("team registry must default to direct-owner execution")
    roles = {role.get("id"): role for role in team.get("roles", [])}
    if set(roles) != ROLE_IDS:
        errors.append(f"team registry roles differ: {set(roles)}")
    for role_id, role in roles.items():
        if not role.get("activate_when"):
            errors.append(f"team role {role_id} must define activate_when")
        if "standing" in role or "default_model_tier" in role:
            errors.append(f"team role {role_id} contains a removed role-first default")

    routing = _json(root / "core/model-routing.json", errors)
    if routing.get("default", {}).get("selection") != "inherit":
        errors.append("model routing must inherit by default")
    if set(routing.get("tiers", {})) != {"standard", "deep"}:
        errors.append("model routing must contain exactly standard and deep")
    allowed_models = {"gpt-5.6-sol", "gpt-5.6-terra", "opus", "sonnet"}
    routing_text = json.dumps(routing).lower()
    for model in ("haiku", "luna"):
        if re.search(rf'"model"\s*:\s*"[^"]*{model}', routing_text):
            errors.append(f"forbidden model selected: {model}")

    routing_cases = _json(root / "core/routing-cases.json", errors)
    if routing_cases.get("schema_version") != 3:
        errors.append("routing cases must use behavioral schema version 3")
    case_fields = {
        "id", "request", "topology", "allowed_specialists", "required_specialists",
        "coordination_required", "max_handoffs_before_visible",
        "max_process_artifacts", "durable_truth_expectation",
        "user_meta_narration_allowed", "required_safety_invariants",
        "verification_required", "independent_evidence_required",
    }
    for case in routing_cases.get("cases", []):
        missing = case_fields - set(case)
        if missing:
            errors.append(f"routing case {case.get('id')} missing fields {sorted(missing)}")
        unknown_safety = set(case.get("required_safety_invariants", [])) - SAFETY_IDS
        if unknown_safety:
            errors.append(f"routing case {case.get('id')} has unknown safety ids {sorted(unknown_safety)}")

    debugging_cases = _json(root / "core/debugging-cases.json", errors)
    activations = {
        case.get("activate_systematic_debugging")
        for case in debugging_cases.get("cases", [])
    }
    if activations != {False, True}:
        errors.append("debugging cases must cover positive and negative activation")

    for role in ROLE_IDS:
        skill_name = "haf" if role == "orchestrator" else f"haf-{role}"
        skill_path = root / "skills" / skill_name / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"missing skill: {skill_path}")
        else:
            metadata = _frontmatter(skill_path, errors)
            if metadata.get("name") != skill_name:
                errors.append(f"{skill_path}: wrong skill name")
            if len(metadata.get("description", "")) < 20:
                errors.append(f"{skill_path}: description too short")
            extra = set(metadata) - {"name", "description"}
            if extra:
                errors.append(f"{skill_path}: unsupported frontmatter keys {sorted(extra)}")

        codex_agent = root / "adapters/codex/agents" / f"haf-{role}.toml"
        claude_agent = root / "agents" / f"haf-{role}.md"
        if not codex_agent.is_file():
            errors.append(f"missing Codex agent: {role}")
        else:
            text = codex_agent.read_text()
            for field in ("name", "description", "developer_instructions"):
                if not re.search(rf"(?m)^{field}\s*=", text):
                    errors.append(f"{codex_agent}: missing {field}")
            fixed_model = re.search(r'(?m)^model\s*=\s*"([^"]+)"', text)
            if fixed_model and fixed_model.group(1) not in allowed_models:
                errors.append(f"{codex_agent}: unapproved fixed model")

        if not claude_agent.is_file():
            errors.append(f"missing Claude agent: {role}")
        else:
            metadata = _frontmatter(claude_agent, errors)
            if metadata.get("name") != f"haf-{role}":
                errors.append(f"{claude_agent}: wrong agent name")
            if metadata.get("model") not in {"inherit", "opus", "sonnet"}:
                errors.append(f"{claude_agent}: model must inherit or use an approved override")
            if "effort" in metadata:
                errors.append(f"{claude_agent}: effort must inherit from consequence-based routing")

        if role != "orchestrator":
            for entry_path in (skill_path, codex_agent, claude_agent):
                if entry_path.is_file() and "safety kernel" not in entry_path.read_text().lower():
                    errors.append(f"{entry_path}: directly addressable specialist must apply the safety kernel")

    safety = _json(root / "core/safety-invariants.json", errors)
    invariants = {item.get("id"): item for item in safety.get("invariants", [])}
    if set(invariants) != SAFETY_IDS:
        errors.append(f"safety invariant ids differ: {set(invariants)}")
    invariant_fields = {
        "id",
        "activating_boundary",
        "invariant",
        "deterministic_enforcement",
        "responsibility_lenses",
        "expected_evidence",
        "independent_evidence_required",
    }
    for invariant_id, invariant in invariants.items():
        if set(invariant) != invariant_fields:
            errors.append(f"safety invariant {invariant_id} has wrong fields")

    for skill_path in sorted((root / "skills").glob("*/SKILL.md")):
        metadata = _frontmatter(skill_path, errors)
        expected_name = skill_path.parent.name
        if metadata.get("name") != expected_name:
            errors.append(f"{skill_path}: skill name must match its directory")
        if len(metadata.get("description", "")) < 20:
            errors.append(f"{skill_path}: description too short")
        extra = set(metadata) - {"name", "description"}
        if extra:
            errors.append(f"{skill_path}: unsupported frontmatter keys {sorted(extra)}")

    for required in (
        "core/contracts/communication.md",
        "core/contracts/direct-work.md",
        "core/contracts/safety-kernel.md",
        "core/contracts/track-rigor.md",
        "core/contracts/product-modes.md",
        "core/contracts/ai-products.md",
        "core/contracts/artifacts.md",
        "core/contracts/evidence.md",
        "core/contracts/handoffs.md",
        "scripts/install.py",
        "scripts/haf.py",
        "scripts/replay.py",
        "docs/design/lightweight-default.md",
        "README.md",
        "LICENSE",
    ):
        if not (root / required).is_file():
            errors.append(f"missing required file: {required}")

    behavioral_runtime_roots = [root / "core", root / "skills", root / "agents", root / "adapters"]
    path_safety_roots = [*behavioral_runtime_roots, root / "scripts"]
    if (root / "docs/superpowers").exists():
        errors.append("legacy docs/superpowers execution artifacts must not be distributed")
    current_home_prefix = str(Path.home().resolve()) + "/"
    for runtime_root in behavioral_runtime_roots:
        for path in runtime_root.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".json", ".toml", ".py", ".yaml"}:
                text = path.read_text(errors="replace")
                if "superpowers" in text.lower():
                    errors.append(f"legacy Superpowers runtime requirement: {path}")

    for runtime_root in path_safety_roots:
        for path in runtime_root.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".json", ".toml", ".py", ".yaml"}:
                text = path.read_text(errors="replace")
                if current_home_prefix in text:
                    errors.append(f"machine-specific path in runtime file: {path}")
    return errors


def main():
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("High Agency Framework repository is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
