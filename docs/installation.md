# Installation

## Recommendation

Use the included installer for Codex. It installs the direct-owner HAF skill, lazy specialist skills, custom agents, and a short global guidance block as one reversible unit. Re-running install upgrades the current HAF copy after moving the previous copy into the receipt backup. Use the native Claude marketplace commands for Claude Code.

## Codex: inspect before changing anything

```bash
python3 scripts/install.py audit --platform codex
```

The audit is read-only. It reports standalone skills, custom agents, whether HAF already exists, and what a clean profile would quarantine or disable.

## Codex profiles

### Preserve

```bash
python3 scripts/install.py install --platform codex --profile preserve
```

Preserve installs HAF alongside existing skills, agents, and plugins. It:

1. copies the plugin to `~/.codex/plugins/high-agency-framework`;
2. adds its local personal marketplace entry;
3. copies `haf-*.toml` custom agents to `~/.codex/agents`;
4. inserts or refreshes one marked HAF block in `~/.codex/AGENTS.md`;
5. asks the Codex CLI to install the plugin from the marketplace;
6. records backups and a receipt under `~/.codex/haf-backups/`.

### Clean

```bash
python3 scripts/install.py install --platform codex --profile clean --yes
```

Clean performs the preserve installation and also:

- moves standalone user skills from `~/.codex/skills/` except `.system` into quarantine;
- moves skills from `~/.agents/skills/` into quarantine;
- moves non-HAF custom agents into quarantine;
- changes enabled third-party plugin entries to disabled;
- preserves first-party OpenAI bundled/runtime plugins because they provide tools such as documents, browser, PDF, and spreadsheets rather than a competing product-development workflow.

This deactivates every Superpowers source the Codex installer manages where HAF replaces it: standalone skills are quarantined and configured third-party plugin entries are disabled. It does not delete them, and the receipt restores the previous state.

Quarantine is deliberate: “clean” means a HAF-only behavioral setup, not irreversible deletion.

## Restore

Each install prints a `receipt_path`. Restore the exact previous configuration—including the prior HAF version during an upgrade—with:

```bash
python3 scripts/install.py restore --platform codex \
  --receipt ~/.codex/haf-backups/<timestamp>/receipt.json
```

If `--receipt` is omitted, the installer uses the latest receipt.

## Codex marketplace-only alternative

```bash
codex plugin marketplace add joseruicruz/high-agency-framework
codex plugin add high-agency-framework@high-agency-framework
```

This installs the plugin skills. It does not copy the Codex custom-agent TOML files or add the global HAF routing block, so it is not the recommended full-team installation.

## Claude Code

Inside Claude Code:

```text
/plugin marketplace add joseruicruz/high-agency-framework
/plugin install high-agency-framework@high-agency-framework
/reload-plugins
```

The Claude plugin contains `agents/`, `skills/`, and `settings.json`. The compatibility setting selects `haf-orchestrator`, which now completes bounded work directly and coordinates only when coordination has real value. Teammates remain lazy and directly addressable by name or `@` mention. Their model setting is `inherit`; consequence-based overrides remain available. If a future Claude plugin schema supports omitting the compatibility default without changing discovery, the setting can be removed rather than forcing an Orchestrator hop.

For a clean personal profile in Claude Code, use its installed-plugin and local-configuration settings to deactivate any Superpowers plugin or standalone source that HAF replaces; this repository does not assume an unsupported uninstall command. Then run `/reload-plugins` and start a new session so the updated catalog and guidance are applied.

## Verify

Codex:

```bash
codex plugin list --json
ls ~/.codex/agents/haf-*.toml
```

Claude Code:

```bash
claude plugin list
claude plugin validate .
```

Both platforms should be tested in a new session because agent catalogs and persistent guidance are resolved at session start. A healthy bounded-work smoke test should use one owner, avoid framework/classification narration, create no process artifacts, run relevant verification, and update durable truth only when it changed.
