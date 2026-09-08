# High Agency Framework

High Agency Framework (HAF) is a lightweight product-development playbook for AI coding agents.

HAF 0.3 defaults to **one capable owner completing bounded work end to end**. That owner applies Product, Experience, Architecture, Engineering, Quality, and Documentation lenses in one context. Separate specialists remain available for consequential judgment, independent evidence, clean parallel work, or real multi-owner coordination.

The aim is simple: move quickly without losing durable product truth or weakening important safety boundaries.

## How it works

```mermaid
flowchart TD
  A["User outcome"] --> B["One direct owner"]
  B --> C["Apply six compact lenses silently"]
  C --> D{"Consequential uncertainty, independence, safety, or coordination needed?"}
  D -->|"No"| E["Build or answer directly"]
  D -->|"Yes"| F["Targeted specialist or coordinated work"]
  F --> E
  E --> G["Fresh verification"]
  G --> H{"Accepted or implemented truth changed?"}
  H -->|"Yes"| I["Update canonical docs"]
  H -->|"No"| J["No documentation churn"]
  I --> K["Result, evidence, residual risk"]
  J --> K
  L["Safety kernel"] -. "always protects activated boundaries" .-> C
```

The six lenses are short questions, not six handoffs:

- **Product:** What outcome or learning matters, and what behavior is accepted?
- **Experience:** Is the central journey understandable, accessible, and complete?
- **Architecture:** Does this respect boundaries and avoid an expensive dead end?
- **Engineering:** What is the smallest complete implementation using current patterns?
- **Quality:** What fresh evidence proves the central claim and relevant failure behavior?
- **Documentation:** Which changed truth must remain accurate for future work?

For interface work, HAF applies a [stack-neutral construction contract](core/contracts/interface-construction.md): inspect the project's real journeys, tokens, components, and conventions; reuse before creating; separate visual changes from behavioral changes; prefer approved accessible primitives for complex interaction; and promote shared components only when reuse is real. Component registries, design tools, skills, and MCP servers remain optional project choices.

## When specialists activate

HAF keeps Product, Designer, Architect, Engineer, QA, Reviewer, Steward, and Researcher specialists lazy and directly addressable. A specialist activates only when:

- unresolved Product, Experience, or Architecture judgment materially changes the result;
- independent QA or Review adds credible protection;
- the [safety kernel](core/contracts/safety-kernel.md) requires independence;
- clean bounded parallel work saves time without conflicting writes;
- bounded evidence retrieval can be delegated safely; or
- several owners, dependencies, sessions, gates, or recovery paths need coordination.

`haf-orchestrator` remains available for compatibility. On bounded work it behaves as the direct owner; it becomes a coordinator only when coordination creates value.

## Safety stays non-negotiable

The direct default does not weaken authentication, authorization, sensitive-data handling, accepted-state boundaries, allowed transitions, deterministic IDs/arithmetic/permissions/money, duplicate-execution protection, consequential confirmation, action and spend limits, provenance, secrets/context minimization, or truthful failure states.

These boundaries are defined in the human-readable [Safety Kernel](core/contracts/safety-kernel.md) and the machine-readable [safety invariant mapping](core/safety-invariants.json). Security, privacy, money, consequential external actions, authoritative migrations, and Production readiness retain targeted independent evidence.

## Continuous documentation without paperwork

HAF treats documentation as current product truth, not a process diary.

```bash
python3 scripts/haf.py init-project --root .
python3 scripts/haf.py new-work "Checkout recovery" --root .
python3 scripts/haf.py validate --root .
```

`init-project` creates only `docs/high-agency/PROJECT.md`. `new-work` creates one compact `WORK.md` for cross-session continuity. Product, Experience, Architecture, Engineering, Quality, and Operations documents are added or updated when real accepted truth needs them.

The legacy `new-initiative` command remains as an alias, and existing `MANIFEST.md`/`STATE.md` layouts remain valid. HAF does not delete or migrate old project documentation automatically.

Product mode, Track, and Rigor remain available as optional advanced vocabulary. Routine work does not record or narrate them.

## AI-native product work

When AI is central to Product value, state, or a consequential decision, HAF activates the [AI Product Development contract](core/contracts/ai-products.md). It starts with the simplest evaluated architecture, keeps authoritative state deterministic, exercises the real model, and separates four evidence lanes:

1. deterministic contracts;
2. provider integration;
3. live-model capability;
4. Product or domain judgment.

Sentinel examples are early warnings only. A few successful outputs cannot establish reliability, general quality, safety, consistency, or Product value.

## Model routing

HAF inherits the active model for routine work and uses standard reasoning for bounded execution. It escalates capability or effort because of consequence, ambiguity, independence needs, or expensive reversal—not because a teammate title has a fixed model. See [Model Routing](docs/model-routing.md).

## Install

Codex:

```bash
git clone https://github.com/joseruicruz/high-agency-framework.git
cd high-agency-framework
python3 scripts/install.py audit --platform codex
python3 scripts/install.py install --platform codex --profile preserve
```

Claude Code:

```text
/plugin marketplace add joseruicruz/high-agency-framework
/plugin install high-agency-framework@high-agency-framework
/reload-plugins
```

Read [Installation](docs/installation.md) for reversible clean profiles and restore behavior. Start a new session after upgrading so agent and skill catalogs refresh.

## Repository map

```text
core/                  Portable execution, safety, team, routing, and artifact contracts
skills/                Direct HAF entry point and lazy specialist methods
agents/                Claude Code teammate definitions
adapters/codex/agents  Codex teammate definitions
scripts/               Installer, project helper, replay diagnostics, and validation
tests/                 Structural, behavioral, installer, workspace, and replay evidence
docs/design/           Accepted design truth and historical provenance
```

## Current release

**HAF 0.3.0** replaces role-pipeline defaults with direct ownership, preserves continuous durable documentation, adds an explicit safety kernel and invariant mapping, makes model routing consequence-based, and introduces behavioral replay diagnostics for operational lightness and safety.

## License

MIT. See [LICENSE](LICENSE).
