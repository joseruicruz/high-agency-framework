#!/usr/bin/env python3
"""Small, dependency-free workspace helper for High Agency Framework."""

import argparse
import datetime as dt
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROJECT_TEMPLATES = ROOT / "core/templates/project"
INITIATIVE_TEMPLATES = ROOT / "core/templates/initiative"
WORK_TEMPLATE = INITIATIVE_TEMPLATES / "WORK.md"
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
    """Create only the project map and never overwrite current truth."""
    root = Path(root).resolve()
    destination = root / "docs/high-agency"
    target = destination / "PROJECT.md"
    return [target] if _write_new(PROJECT_TEMPLATES / "PROJECT.md", target) else []


def slugify(value):
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "initiative"


def new_work(
    root,
    title,
    track=None,
    rigor=None,
    mode=None,
    artifacts=None,
    date=None,
):
    """Create one compact WORK.md; advanced controls remain optional metadata."""
    root = Path(root).resolve()
    date = date or dt.date.today().isoformat()
    track = track.lower() if track else None
    rigor = rigor.lower() if rigor else None
    mode = mode.lower() if mode else None
    if track and track not in {"direct", "micro", "standard", "initiative"}:
        raise ValueError("track must be direct, micro, standard, or initiative")
    if rigor and rigor not in {"light", "standard", "high"}:
        raise ValueError("rigor must be light, standard, or high")
    if mode and mode not in {"exploration", "prototype", "production"}:
        raise ValueError("mode must be exploration, prototype, or production")
    normalized_artifacts = []
    for artifact in artifacts or ():
        normalized = artifact.removesuffix(".md")
        if normalized not in OPTIONAL_ARTIFACTS:
            raise ValueError(f"unknown optional artifact: {artifact}")
        normalized_artifacts.append(normalized)

    path = root / "docs/high-agency/initiatives" / f"{date}-{slugify(title)}"
    if path.exists():
        raise FileExistsError(f"work already exists: {path}")
    path.mkdir(parents=True)
    values = {
        "TITLE": title,
        "DATE": date,
    }
    _write_new(WORK_TEMPLATE, path / "WORK.md", values)
    for artifact in normalized_artifacts:
        _write_new(
            INITIATIVE_TEMPLATES / f"{artifact}.md",
            path / f"{artifact}.md",
            values,
        )
    controls = [("Product mode", mode), ("Track", track), ("Rigor", rigor)]
    selected = [(label, value.title()) for label, value in controls if value]
    if selected:
        work = path / "WORK.md"
        rendered = work.read_text().rstrip() + "\n\n## Advanced controls\n\n"
        rendered += "\n".join(f"- {label}: {value}" for label, value in selected) + "\n"
        work.write_text(rendered)
    return path


def new_initiative(*args, **kwargs):
    """Compatibility alias for the preferred new_work helper."""
    return new_work(*args, **kwargs)


def validate_project(root):
    root = Path(root).resolve()
    base = root / "docs/high-agency"
    errors = []
    if not (base / "PROJECT.md").is_file():
        errors.append("missing docs/high-agency/PROJECT.md")
    for collection in (base / "initiatives", base / "work"):
        if collection.is_dir():
            for path in sorted(collection.iterdir()):
                if not path.is_dir():
                    continue
                compact = (path / "WORK.md").is_file()
                legacy = (path / "MANIFEST.md").is_file() and (path / "STATE.md").is_file()
                if not compact and not legacy:
                    errors.append(
                        f"{path.name}: expected WORK.md or legacy MANIFEST.md and STATE.md"
                    )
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

    def add_work_arguments(work_parser):
        work_parser.add_argument("title")
        work_parser.add_argument("--root", default=".")
        work_parser.add_argument("--track")
        work_parser.add_argument("--rigor")
        work_parser.add_argument("--mode")
        work_parser.add_argument("--artifacts", default="")

    work_parser = subparsers.add_parser("new-work", help="Create one compact WORK.md.")
    add_work_arguments(work_parser)
    initiative_parser = subparsers.add_parser(
        "new-initiative", help="Compatibility alias for new-work."
    )
    add_work_arguments(initiative_parser)

    validate_parser = subparsers.add_parser("validate", help="Check HAF project-truth structure.")
    validate_parser.add_argument("--root", default=".")

    args = parser.parse_args(argv)
    if args.command == "init-project":
        created = init_project(args.root)
        print(f"Created {len(created)} missing HAF project files.")
        return 0
    if args.command in {"new-work", "new-initiative"}:
        try:
            path = new_work(
                args.root,
                args.title,
                track=args.track,
                rigor=args.rigor,
                mode=args.mode,
                artifacts=_parse_artifacts(args.artifacts),
            )
        except (ValueError, FileExistsError) as error:
            parser.error(str(error))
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
