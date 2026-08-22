# High Agency Framework

High Agency Framework (HAF) is an adaptive product-development system for AI coding agents.

It gives an AI team clear Product, Design, Architecture, Engineering, QA, Review, Research, and Stewardship responsibilities—while keeping the workflow proportional to the request.

A quick question should receive a quick answer. A prototype should produce something visible early. A production change should receive the protection its real risk requires.

## Why HAF exists

AI coding tools tend to fail in two opposite ways:

- one general-purpose agent tries to make every kind of decision itself; or
- every request is forced through a large multi-agent process with excessive plans, documents, reviews, and tests.

HAF provides a middle path. It routes each decision to the right owner, coordinates only when coordination creates value, and keeps one current source of project truth without turning documentation into ceremony.

## How it works

For each request, HAF considers three independent controls:

| Control | Question | Options |
|---|---|---|
| **Mode** | What is the work optimizing for? | Exploration, Prototype, Production |
| **Track** | How much coordination is needed? | Direct, Micro, Standard, Initiative |
| **Rigor** | How much evidence and protection are needed? | Light, Standard, High |

These controls do not imply one another. A one-line authentication fix can be Micro/High. A substantial learning prototype can be Standard/Light. A bounded Product question can remain Direct/Light with no artifact at all.

```mermaid
flowchart LR
  A["User request"] --> B["Establish Mode, Track, and Rigor"]
  B --> C{"One bounded owner?"}
  C -->|"Yes"| D["Route directly"]
  C -->|"No"| E["Use the smallest coordinated workflow"]
  D --> F["Visible or verified result"]
  E --> F
  F --> G["Update durable truth only when useful"]
```

## The team

| Teammate | Owns |
|---|---|
| **Orchestrator** | Classification, routing, handoffs, state, gates, recovery, closure |
| **Product** | Problem framing, Product intent, behavior, slicing, outcome decisions |
| **Designer** | Experience, flows, accessibility, prototypes, design context, systems and tokens |
| **Architect** | Long-term technical direction, stack, boundaries, contracts and migrations |
| **Engineer** | Implementation, debugging, refactoring, integration and verification |
| **QA** | Risk-based independent evidence and quality conclusions |
| **Reviewer** | Proportional fresh-context challenge |
| **Steward** | Health, monitoring, incidents, maintenance, debt and drift |
| **Researcher** | Optional bounded evidence retrieval and source verification |

The Orchestrator is not a mandatory manager. A bounded request goes directly to one teammate. Coordination activates only for real dependencies, handoffs, durable state, material gates, or recovery.

## Fast prototypes without losing Product context

Prototype mode optimizes for learning through one visible central path:

- one user;
- one meaningful action;
- one observable outcome;
- a time **Appetite** that constrains scope;
- a **first-visible checkpoint** before secondary hardening.

The default personal calibration is a visible result in roughly 30–60 minutes and a roughly two-hour iteration, normally with no more than one handoff before the result. These are configurable scope controls—not an SLA or mandatory intake form.

Product intent, experience direction, design tokens, safety boundaries, and important assumptions remain accurate but progressive. HAF can mark important decisions as accepted, provisional, or deferred when that improves continuity. It does not require every detail of a future production system before the prototype can be seen.

At the end of a prototype, HAF requires an explicit disposition: discard it, keep it as research, harden it, selectively rewrite it, or rebuild from the validated experience.

See [Product Modes](core/contracts/product-modes.md).

## AI-native product development

When AI behavior is central to the product, HAF activates a conditional [AI Product Development contract](core/contracts/ai-products.md). It explains before implementation:

- what AI may judge, generate, propose, or select;
- what deterministic software and the user retain authority over;
- how context, memory, retrieval, tools, and product state are used;
- whether calls are single, sequential, parallel, routed, agent-controlled, or evaluator-driven;
- how users verify and correct AI behavior;
- how quality, latency, cost, retries, and failure are evaluated.

HAF starts with the simplest credible architecture and supports:

- a single model call;
- prompt chains;
- parallel analysis;
- routing;
- a single agent with tools;
- orchestrator-worker systems;
- evaluator–optimizer loops.

More calls or agents are allowed when they earn their complexity through representative evidence. Multiple calls do not automatically mean multiple agents.

AI output is treated as an untrusted proposal. Deterministic software owns permissions, authoritative IDs and arithmetic, accepted product state, and whether consequential actions execute. Mocks can verify plumbing, but a prototype whose value depends on AI must exercise the real model.

AI evaluation separates four questions:

1. Do deterministic contracts and state changes work?
2. Does the real provider integration work?
3. Does the live model produce sufficiently good behavior?
4. Does the result create the intended Product value?

The AI contract extends the existing teammates. It does not add an AI teammate or require a separate AI documentation system for every project.

## Example routes

| Request | Likely route |
|---|---|
| Answer a bounded Product question | Product · Direct/Light · no artifact |
| Change an accepted button label | Engineer · Micro/Light |
| Prototype accepted behavior | Engineer · Micro/Light · visible central path first |
| Explore a new interaction | Product framing → Designer or Engineer based on the uncertainty |
| Prototype AI-generated value | Product → Engineer · real model observations |
| Build an AI agent that changes product state | Product/Designer/Architect → Engineer → risk-triggered QA |
| Generate a multi-part AI report | Product/Architect → Engineer → targeted AI evaluation |
| Migrate production data | Architect → Engineer → QA + Reviewer · Initiative/High |

## Project knowledge

HAF can create an optional, predictable documentation layer in a product repository:

```bash
python3 scripts/haf.py init-project --root .
python3 scripts/haf.py new-initiative "Checkout recovery" \
  --root . --track standard --rigor high \
  --artifacts product,evidence,technical,plan,verification,outcome
```

Current project truth lives under `docs/high-agency/`. Files are updated in place, Git preserves ordinary history, and optional artifacts are created only when they improve continuity, handoff, evidence, or safety.

See [Project Knowledge](docs/project-knowledge.md).

## Install in Codex

```bash
git clone https://github.com/joseruicruz/high-agency-framework.git
cd high-agency-framework
python3 scripts/install.py audit --platform codex
python3 scripts/install.py install --platform codex --profile preserve
```

The installer also supports a reversible `clean` profile for an HAF-focused personal setup. Read [Installation](docs/installation.md) before using it.

Reload Codex and begin a new task after installation so the updated skills and teammates are discovered.

## Install in Claude Code

```text
/plugin marketplace add joseruicruz/high-agency-framework
/plugin install high-agency-framework@high-agency-framework
/reload-plugins
```

## What HAF deliberately avoids

- mandatory PRDs or architecture documents;
- a committee of agents for every request;
- universal TDD, QA, or independent review;
- speculative platforms and future-scale infrastructure;
- mandatory AI architecture packages or enormous eval suites;
- letting AI directly become authoritative product state;
- silently treating prototype code as production-ready;
- maintaining separate Claude and Codex frameworks by hand.

## Repository structure

```text
core/                  Portable team, routing, artifact and behavior contracts
skills/                Model-invoked HAF methods
agents/                Claude Code teammate definitions
adapters/codex/agents  Codex teammate definitions
scripts/               Installer, workspace helper and validation
tests/                 Structural, installer and behavioral contracts
docs/design/           Design provenance
```

## Current release

**HAF 0.2.0** adds operational Product modes, the Prototype fast path, explicit Prototype disposition, AI Product Architecture, deterministic AI authority, proportionate AI evaluation, and behavioral protections against framework overkill.

The framework contracts, routing, role ownership, templates, installer, and automated tests are implemented. Real-world pilot evidence—especially time to first visible prototype, AI evaluation economics, and Prototype-to-Production outcomes—must still be gathered through use. The OperatingModel vNext application discussed during this design work is a separate product pilot and is not part of the HAF repository.

## License

MIT. See [LICENSE](LICENSE).
