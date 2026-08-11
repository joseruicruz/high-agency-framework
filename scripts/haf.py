#!/usr/bin/env python3
"""Small, dependency-free workspace helper for High Agency Framework."""

import argparse
import datetime as dt
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROJECT_TEMPLATES = ROOT / "core/templates/project"
INITIATIVE_TEMPLATES = ROOT / "core/templates/initiative"
OPTIONAL_ARTIFACTS = {
    "product",
    "evidence",
    "experience",
    "technical",
    "plan",
    "verification",
    "review",
    "operations",
    "outcome",
}


def _render(text, values):
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def _write_new(source, destination, values=None):
    if destination.exists():
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    content = source.read_text()
    destination.write_text(_render(content, values or {}))
    return True


def init_project(root):
    """Create missing project-truth routes and never overwrite current truth."""
    root = Path(root).resolve()
    destination = root / "docs/high-agency"
    created = []
    for source in sorted(PROJECT_TEMPLATES.rglob("*")):
        if not source.is_file():
            continue
        target = destination / source.relative_to(PROJECT_TEMPLATES)
        if _write_new(source, target):
            created.append(target)
    return created


def slugify(value):
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "initiative"


def new_initiative(
    root,
    title,
    track="standard",
    rigor="standard",
    mode="production",
    artifacts=None,
    date=None,
):
    """Create one canonical initiative with only explicitly requested optional artifacts."""
    root = Path(root).resolve()
    date = date or dt.date.today().isoformat()
    track = track.lower()
    rigor = rigor.lower()
    mode = mode.lower()
    if track not in {"direct", "micro", "standard", "initiative"}:
        raise ValueError("track must be direct, micro, standard, or initiative")
    if rigor not in {"light", "standard", "high"}:
        raise ValueError("rigor must be light, standard, or high")
    if mode not in {"exploration", "prototype", "production"}:
        raise ValueError("mode must be exploration, prototype, or production")

    path = root / "docs/high-agency/initiatives" / f"{date}-{slugify(title)}"
    if path.exists():
        raise FileExistsError(f"initiative already exists: {path}")
    path.mkdir(parents=True)
    values = {
        "TITLE": title,
        "TRACK": track.title(),
        "RIGOR": rigor.title(),
        "MODE": mode.title(),
        "DATE": date,
    }
    for required in ("MANIFEST.md", "STATE.md"):
        _write_new(INITIATIVE_TEMPLATES / required, path / required, values)

    for artifact in artifacts or ():
        normalized = artifact.removesuffix(".md") if hasattr(str, "removesuffix") else artifact[:-3] if artifact.endswith(".md") else artifact
        if normalized not in OPTIONAL_ARTIFACTS:
            raise ValueError(f"unknown optional artifact: {artifact}")
        _write_new(INITIATIVE_TEMPLATES / f"{normalized}.md", path / f"{normalized}.md", values)
    return path


def validate_project(root):
    root = Path(root).resolve()
    base = root / "docs/high-agency"
    errors = []
    if not (base / "PROJECT.md").is_file():
        errors.append("missing docs/high-agency/PROJECT.md")
    initiatives = base / "initiatives"
    if initiatives.is_dir():
        for path in sorted(initiatives.iterdir()):
            if not path.is_dir():
                continue
            for required in ("MANIFEST.md", "STATE.md"):
                if not (path / required).is_file():
                    errors.append(f"{path.name}: missing {required}")
            for file in path.glob("*-v[0-9]*.md"):
                errors.append(f"{path.name}: versioned canonical artifact {file.name}")
    return errors


def _parse_artifacts(value):
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Manage High Agency Framework project truth.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init-project", help="Create missing project-truth routes.")
    init_parser.add_argument("--root", default=".")

    initiative_parser = subparsers.add_parser("new-initiative", help="Create one canonical initiative folder.")
    initiative_parser.add_argument("title")
    initiative_parser.add_argument("--root", default=".")
    initiative_parser.add_argument("--track", default="standard")
    initiative_parser.add_argument("--rigor", default="standard")
    initiative_parser.add_argument("--mode", default="production")
    initiative_parser.add_argument("--artifacts", default="")

    validate_parser = subparsers.add_parser("validate", help="Check HAF project-truth structure.")
    validate_parser.add_argument("--root", default=".")

    args = parser.parse_args(argv)
    if args.command == "init-project":
        created = init_project(args.root)
        print(f"Created {len(created)} missing HAF project files.")
        return 0
    if args.command == "new-initiative":
        path = new_initiative(
            args.root,
            args.title,
            track=args.track,
            rigor=args.rigor,
            mode=args.mode,
            artifacts=_parse_artifacts(args.artifacts),
        )
        print(path)
        return 0
    errors = validate_project(args.root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("HAF project structure is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
