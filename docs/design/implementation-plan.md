# High Agency Framework v0.1 Implementation Plan

> Historical implementation provenance. The current accepted runtime design is [HAF 0.3 Lightweight Default](lightweight-default.md).

Status: approved for implementation on 2026-08-11.

## Outcome

Publish and install a portable, adaptive product-development team that the user can direct in product language. The same role contracts, Track/Rigor rules, capability definitions, artifact lifecycle, and communication policy must drive both Codex and Claude Code.

## Product decisions locked for v0.1

- One public repository: `high-agency-framework`.
- One canonical framework core; platform adapters translate it without forking its behavior.
- Team: Orchestrator, Product, Designer, Architect, Engineer, QA, Reviewer, Steward, with Researcher as an optional helper.
- Work is classified by Track (Direct, Micro, Standard, Initiative) and Rigor (Light, Standard, High).
- Minimum Sufficient Process: create only the coordination and evidence the work needs.
- Canonical documents hold current truth; history records why the truth changed.
- the user is the product decision-maker. Teammates explain technical concepts plainly, introduce useful technical terms, and ask only about material product choices.
- Model routing is automatic and limited to two tiers:
  - Deep: Codex Sol / Claude Opus.
  - Standard: Codex Terra / Claude Sonnet.
- No Haiku, Luna, or equivalent low tier.
- Installation can preserve existing extensions or create a reversible clean profile. Clean means quarantine and disable, never delete.

## Build sequence

1. Package the approved design ledger and compact team review as design provenance.
2. Define the portable core as machine-readable role and model registries plus shared human-readable contracts.
3. Author one Orchestrator skill, eight teammate skills, and shared evidence/communication behavior using progressive disclosure.
4. Add Codex custom-agent TOML adapters and Claude agent Markdown adapters.
5. Add a dual-compatible plugin manifest and marketplace catalog.
6. Implement a standard-library installer with `audit`, `install`, `restore`, and `uninstall` behavior.
7. Implement validators and behavioral contract tests before declaring the package ready.
8. Validate with the Codex plugin validator, Claude plugin validator, Python tests, and a clean temporary-home installation.
9. Initialize Git, commit v0.1, create the public GitHub repository, and push `main`.
10. Run the user's personal Codex clean-profile installation, verify plugin and agent discovery, and provide the first-use commands.

## Verification gates

- Every canonical role exists in the registry and both adapters.
- Every role has purpose, authority, capabilities, outputs, Track/Rigor behavior, and model tier.
- Orchestrator routes a button copy change without ceremonies and routes a high-risk initiative through explicit gates.
- Model routing never selects Luna, Haiku, or an unapproved tier.
- Skills have valid frontmatter and bounded descriptions.
- Plugin and marketplace manifests validate.
- Installer dry run is side-effect free; clean installation produces a restorable receipt and quarantine directory.
- Repository contains no secrets, generated caches, or machine-specific absolute paths.

## Deliberate v0.1 boundaries

- No autonomous production deployment or external communication.
- No always-running background process. Steward provides monitor definitions and safe scheduled-work recipes; activation remains an explicit platform/user action.
- No MCP server is required for the core framework.
- Market skills such as Impeccable and Karpathy Guidelines are composed where useful, not copied wholesale or made global requirements.
- Claude installation is packaged and documented but is not performed in this implementation session.
