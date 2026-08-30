#!/usr/bin/env python3
"""Reversible installer for the High Agency Framework adapters."""

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
from pathlib import Path


PLUGIN_NAME = "high-agency-framework"
FIRST_PARTY_MARKETPLACES = {"openai-bundled", "openai-primary-runtime"}


def _timestamp():
    return dt.datetime.now().strftime("%Y%m%d-%H%M%S-%f")


def _children(path):
    if not path.is_dir():
        return []
    return sorted(path.iterdir())


def audit_codex(home):
    home = Path(home).expanduser().resolve()
    codex_skills = [path for path in _children(home / ".codex/skills") if path.name != ".system"]
    shared_skills = _children(home / ".agents/skills")
    agents = _children(home / ".codex/agents")
    plugin_path = home / ".codex/plugins" / PLUGIN_NAME
    return {
        "home": str(home),
        "standalone_skills": [str(path) for path in codex_skills + shared_skills],
        "custom_agents": [str(path) for path in agents],
        "haf_plugin_present": plugin_path.is_dir(),
        "clean_profile_effect": {
            "quarantine_skill_count": len(codex_skills) + len(shared_skills),
            "quarantine_non_haf_agent_count": len([p for p in agents if not p.name.startswith("haf-")]),
            "preserve_first_party_plugins": sorted(FIRST_PARTY_MARKETPLACES),
            "disable_other_plugin_entries": True,
        },
    }


def _copy_backup(source, destination):
    if not source.exists():
        return False
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source.is_dir():
        shutil.copytree(source, destination)
    else:
        shutil.copy2(source, destination)
    return True


def _move_to_backup(source, backup_root, label, receipt):
    if not source.exists():
        return
    destination = backup_root / "quarantine" / label / source.name
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        raise FileExistsError(destination)
    shutil.move(str(source), str(destination))
    receipt["moved"].append({"original": str(source), "backup": str(destination)})


def _marketplace_entry():
    return {
        "name": PLUGIN_NAME,
        "source": {"source": "local", "path": f"./.codex/plugins/{PLUGIN_NAME}"},
        "policy": {"installation": "AVAILABLE", "authentication": "ON_USE"},
        "category": "Developer Tools",
        "interface": {
            "displayName": "High Agency Framework",
            "description": "A direct-by-default product-building framework with targeted specialists.",
        },
    }


def _write_marketplace(home, backup_root, receipt):
    path = home / ".agents/plugins/marketplace.json"
    existed = path.exists()
    receipt["marketplace_existed"] = existed
    if existed:
        _copy_backup(path, backup_root / "original/marketplace.json")
        data = json.loads(path.read_text())
    else:
        data = {"name": PLUGIN_NAME, "interface": {"displayName": "High Agency Framework"}, "plugins": []}
    data.setdefault("name", PLUGIN_NAME)
    data.setdefault("interface", {"displayName": "High Agency Framework"})
    plugins = data.setdefault("plugins", [])
    plugins[:] = [plugin for plugin in plugins if plugin.get("name") != PLUGIN_NAME]
    plugins.append(_marketplace_entry())
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")
    receipt["marketplace_name"] = data["name"]
    return path


def _plugin_marketplace(plugin_id):
    if "@" not in plugin_id:
        return ""
    return plugin_id.rsplit("@", 1)[1]


def _configure_codex(home, backup_root, receipt, clean, marketplace_name):
    path = home / ".codex/config.toml"
    existed = path.exists()
    receipt["config_existed"] = existed
    if existed:
        _copy_backup(path, backup_root / "original/config.toml")
        lines = path.read_text().splitlines()
    else:
        lines = []

    output = []
    current_plugin = None
    plugin_header = re.compile(r'^\[plugins\."([^"]+)"\]$')
    for line in lines:
        match = plugin_header.match(line.strip())
        if match:
            current_plugin = match.group(1)
        elif line.startswith("["):
            current_plugin = None
        enabled = re.match(r"^(\s*enabled\s*=\s*)true(\s*(?:#.*)?)$", line)
        if clean and current_plugin and enabled:
            marketplace = _plugin_marketplace(current_plugin)
            if marketplace not in FIRST_PARTY_MARKETPLACES and current_plugin != f"{PLUGIN_NAME}@{marketplace_name}":
                line = f"{enabled.group(1)}false{enabled.group(2)}"
        output.append(line)

    haf_header = f'[plugins."{PLUGIN_NAME}@{marketplace_name}"]'
    if haf_header in output:
        index = output.index(haf_header)
        replaced = False
        for position in range(index + 1, len(output)):
            if output[position].startswith("["):
                break
            if output[position].strip().startswith("enabled"):
                output[position] = "enabled = true"
                replaced = True
                break
        if not replaced:
            output.insert(index + 1, "enabled = true")
    else:
        if output and output[-1] != "":
            output.append("")
        output.extend([haf_header, "enabled = true"])

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(output).rstrip() + "\n")
    return path


def _configure_agents_guidance(source_root, home, backup_root, receipt):
    path = home / ".codex/AGENTS.md"
    existed = path.exists()
    receipt["agents_guidance_existed"] = existed
    if existed:
        _copy_backup(path, backup_root / "original/AGENTS.md")
        current = path.read_text()
    else:
        current = ""
    fragment = (source_root / "adapters/codex/AGENTS.fragment.md").read_text().strip()
    pattern = re.compile(
        r"<!-- high-agency-framework:start -->.*?<!-- high-agency-framework:end -->",
        re.DOTALL,
    )
    if pattern.search(current):
        updated = pattern.sub(fragment, current)
    else:
        separator = "\n\n" if current.strip() else ""
        updated = current.rstrip() + separator + fragment + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(updated)
    return path


def _copy_plugin(source_root, target, backup_root, receipt):
    if target.exists():
        _move_to_backup(target, backup_root, "preexisting-plugin", receipt)

    ignored_names = {".git", "__pycache__", ".pytest_cache", ".DS_Store"}

    def ignore(directory, names):
        ignored = [name for name in names if name in ignored_names]
        if Path(directory).resolve() == (source_root / "docs").resolve() and "superpowers" in names:
            ignored.append("superpowers")
        return ignored

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source_root, target, ignore=ignore)
    receipt["created"].append(str(target))


def _install_codex_agents(source_root, home, backup_root, receipt):
    source = source_root / "adapters/codex/agents"
    destination = home / ".codex/agents"
    destination.mkdir(parents=True, exist_ok=True)
    for agent in sorted(source.glob("haf-*.toml")):
        target = destination / agent.name
        if target.exists():
            _move_to_backup(target, backup_root, "preexisting-haf-agents", receipt)
        shutil.copy2(agent, target)
        receipt["created"].append(str(target))


def _quarantine_user_extensions(home, backup_root, receipt):
    for path in _children(home / ".codex/skills"):
        if path.name != ".system":
            _move_to_backup(path, backup_root, "codex-skills", receipt)
    for path in _children(home / ".agents/skills"):
        _move_to_backup(path, backup_root, "shared-skills", receipt)
    for path in _children(home / ".codex/agents"):
        if not path.name.startswith("haf-"):
            _move_to_backup(path, backup_root, "codex-agents", receipt)


def _run_codex_install(marketplace_name):
    command = ["codex", "plugin", "add", f"{PLUGIN_NAME}@{marketplace_name}", "--json"]
    result = subprocess.run(command, capture_output=True, text=True)
    combined = (result.stdout + "\n" + result.stderr).strip()
    if result.returncode and "already installed" not in combined.lower():
        raise RuntimeError(f"Codex plugin install failed: {combined}")
    return combined


def _manifest_version(plugin_root):
    path = Path(plugin_root) / ".codex-plugin/plugin.json"
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text()).get("version")
    except (json.JSONDecodeError, OSError):
        return None


def install_codex(source_root, home, profile="preserve", run_host_command=True):
    source_root = Path(source_root).resolve()
    home = Path(home).expanduser().resolve()
    if profile not in {"preserve", "clean"}:
        raise ValueError("profile must be preserve or clean")
    if not (source_root / ".codex-plugin/plugin.json").is_file():
        raise FileNotFoundError("source root is not a HAF plugin")

    backup_root = home / ".codex/haf-backups" / _timestamp()
    backup_root.mkdir(parents=True)
    target = home / ".codex/plugins" / PLUGIN_NAME
    receipt = {
        "version": 2,
        "platform": "codex",
        "profile": profile,
        "source_root": str(source_root),
        "installed_version": _manifest_version(source_root),
        "previous_version": _manifest_version(target),
        "backup_root": str(backup_root),
        "moved": [],
        "created": [],
    }

    if profile == "clean":
        _quarantine_user_extensions(home, backup_root, receipt)
    _copy_plugin(source_root, target, backup_root, receipt)
    _install_codex_agents(source_root, home, backup_root, receipt)
    _write_marketplace(home, backup_root, receipt)
    _configure_codex(
        home,
        backup_root,
        receipt,
        clean=profile == "clean",
        marketplace_name=receipt["marketplace_name"],
    )
    _configure_agents_guidance(source_root, home, backup_root, receipt)

    receipt_path = backup_root / "receipt.json"
    receipt["receipt_path"] = str(receipt_path)
    receipt["install_status"] = "files-installed"
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")

    if run_host_command:
        try:
            receipt["host_result"] = _run_codex_install(receipt["marketplace_name"])
        except Exception as error:
            receipt["host_error"] = str(error)
            receipt["install_status"] = "host-registration-failed"
            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
            try:
                restore_codex(home, receipt_path)
                receipt["install_status"] = "rolled-back-after-host-failure"
            except Exception as rollback_error:
                receipt["install_status"] = "rollback-failed"
                receipt["rollback_error"] = str(rollback_error)
            receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
            raise RuntimeError(
                f"Codex host registration failed; recovery receipt: {receipt_path}; "
                f"status: {receipt['install_status']}"
            ) from error

    receipt["install_status"] = "complete"
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
    return receipt


def _remove_path(path):
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists() or path.is_symlink():
        path.unlink()


def restore_codex(home, receipt_path):
    home = Path(home).expanduser().resolve()
    receipt_path = Path(receipt_path).expanduser().resolve()
    receipt = json.loads(receipt_path.read_text())
    if receipt.get("platform") != "codex":
        raise ValueError("receipt is not a Codex installation receipt")
    backup_root = Path(receipt["backup_root"])

    for created in sorted((Path(path) for path in receipt.get("created", [])), key=lambda p: len(p.parts), reverse=True):
        _remove_path(created)
    for item in reversed(receipt.get("moved", [])):
        original = Path(item["original"])
        backup = Path(item["backup"])
        if backup.exists():
            original.parent.mkdir(parents=True, exist_ok=True)
            _remove_path(original)
            shutil.move(str(backup), str(original))

    config = home / ".codex/config.toml"
    config_backup = backup_root / "original/config.toml"
    if receipt.get("config_existed"):
        shutil.copy2(config_backup, config)
    else:
        _remove_path(config)

    marketplace = home / ".agents/plugins/marketplace.json"
    marketplace_backup = backup_root / "original/marketplace.json"
    if receipt.get("marketplace_existed"):
        marketplace.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(marketplace_backup, marketplace)
    else:
        _remove_path(marketplace)

    guidance = home / ".codex/AGENTS.md"
    guidance_backup = backup_root / "original/AGENTS.md"
    if receipt.get("agents_guidance_existed"):
        shutil.copy2(guidance_backup, guidance)
    else:
        _remove_path(guidance)
    return {"restored": True, "receipt_path": str(receipt_path)}


def _latest_receipt(home):
    receipts = sorted((Path(home).expanduser() / ".codex/haf-backups").glob("*/receipt.json"))
    if not receipts:
        raise FileNotFoundError("no HAF installation receipt found")
    return receipts[-1]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install High Agency Framework.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    audit_parser = subparsers.add_parser("audit")
    audit_parser.add_argument("--platform", choices=["codex"], default="codex")
    audit_parser.add_argument("--home", default=str(Path.home()))

    install_parser = subparsers.add_parser("install")
    install_parser.add_argument("--platform", choices=["codex"], default="codex")
    install_parser.add_argument("--profile", choices=["preserve", "clean"], default="preserve")
    install_parser.add_argument("--home", default=str(Path.home()))
    install_parser.add_argument("--yes", action="store_true")
    install_parser.add_argument("--skip-host-command", action="store_true")

    restore_parser = subparsers.add_parser("restore")
    restore_parser.add_argument("--platform", choices=["codex"], default="codex")
    restore_parser.add_argument("--home", default=str(Path.home()))
    restore_parser.add_argument("--receipt")

    args = parser.parse_args(argv)
    source_root = Path(__file__).resolve().parents[1]
    if args.command == "audit":
        print(json.dumps(audit_codex(args.home), indent=2))
        return 0
    if args.command == "install":
        if args.profile == "clean" and not args.yes:
            parser.error("clean profile requires --yes after reviewing `install.py audit`")
        receipt = install_codex(
            source_root,
            args.home,
            profile=args.profile,
            run_host_command=not args.skip_host_command,
        )
        print(json.dumps(receipt, indent=2))
        return 0
    receipt = Path(args.receipt).expanduser() if args.receipt else _latest_receipt(args.home)
    print(json.dumps(restore_codex(args.home, receipt), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
