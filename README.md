# High Agency Framework

High Agency Framework (HAF) is an adaptive AI product team for building prototypes and reliable production products without forcing every request through a heavyweight process.

You can talk to the team in Product language:

> “Help me shape this idea.”

> “Ask the Designer to explore the onboarding.”

> “This behavior is accepted. Have the Engineer implement it.”

> “Turn this prototype into something we can operate in production.”

HAF decides who should own the work, which Product mode it is optimizing for, how much coordination and evidence it needs, which approved model tier to use, and which current-truth documents are worth maintaining.

For multi-step Product work, Product protects one current experience-bearing slice at a time, with only proven supporting work ready now and later candidates kept shallow. Migration, reliability, and security work may instead form legitimate risk-reducing slices. A first meaningful UI experience can serve as a conditional reference for local consistency; it becomes broader design-system truth only when real reuse evidence justifies it.

## The core idea

The framework separates three things that agent setups often mix together:

- **Teammates** own judgment and outcomes.
- **Skills** provide repeatable methods a teammate can load when the situation needs them.
- **Workflows** connect owners and outputs for a particular request.

The Orchestrator is an adaptive routing layer, not a mandatory manager. A bounded request goes directly to one owner. Coordination appears only when there are real dependencies, handoffs, sessions, gates, or recovery needs.

```mermaid
flowchart LR
  A["José's intent"] --> B["Establish Mode, Track, and Rigor"]
  B --> C{"One bounded owner?"}
  C -->|Yes| D["Direct teammate"]
  C -->|No| E["Minimum coordinated workflow"]
  D --> F["Verified outcome"]
  E --> G["Owned artifacts and handoffs"]
  G --> F
  F --> H["Reconcile current project truth"]
```

## Team

| Teammate | Owns | Default model tier |
|---|---|---|
| Orchestrator | Classification, routing, handoffs, state, gates, recovery, closure | Deep |
| Product | Problem framing, Product intent, behavior, slicing, outcome decisions | Deep |
| Designer | Experience, flows, accessibility, prototypes, design context/system/tokens | Deep |
| Architect | Long-term technical direction, stack, boundaries, migrations | Deep |
| Engineer | Production code, debugging, implementation, adaptive tests, verification | Standard |
| QA | Risk-based independent evidence and quality truth | Standard |
| Reviewer | Proportional fresh-context challenge | Deep |
| Steward | Health, monitors, incidents, maintenance, debt, drift | Standard |
| Researcher | Optional bounded evidence retrieval and verification | Standard |

“Deep” means Codex Sol or Claude Opus. “Standard” means Codex Terra or Claude Sonnet. HAF never routes to Luna, Haiku, or a third low tier. See [model routing](docs/model-routing.md).

## Adaptive process

HAF uses three independent controls:

- **Product mode** describes the objective: Exploration, Prototype, or Production.
- **Track** describes coordination: Direct, Micro, Standard, or Initiative.
- **Rigor** describes evidence and protection: Light, Standard, or High.

A one-line authentication change can be Production · Micro/High. A multi-screen learning prototype can be Prototype · Standard/Light. A bounded Exploration question normally finishes Direct/Light without artifacts. The framework starts with the lowest defensible level and reclassifies only when something meaningful changes.

Prototype work can use a time **Appetite** to constrain scope and a **first-visible checkpoint** to protect early learning. For José, HAF calibrates toward a visible central path in roughly 30–60 minutes, a roughly two-hour iteration, and normally no more than one handoff before that result. These are configurable scope defaults, not an SLA or mandatory intake form. See [Product Modes](core/contracts/product-modes.md).

Examples:

| Request | Likely route |
|---|---|
| Change an accepted button label | Engineer · Micro/Light · no artifact |
| Fix a reproducible local bug | Engineer · Micro/Standard · targeted regression evidence |
| Explore a new concept | Product framing → builder selected from the uncertainty · Standard/Light |
| Prototype accepted behavior in an established product | Engineer · Micro/Light · visible central path first |
| Prototype AI-generated value | Product → Engineer · Standard/Light · real model observations |
| Design an AI agent that changes product state | Product/Designer/Architect → Engineer → risk-triggered QA |
| Add a production feature | Product/Designer → Engineer → risk-triggered QA |
| Migrate production data | Architect → Engineer → QA + Reviewer · Initiative/High |
| Review recurring failures and stale truth | Steward → appropriate owner |

## Communication for a non-technical Product Manager

Every teammate must:

- lead with the outcome or recommendation;
- explain technical work in plain product language;
- introduce useful technical terms with a short definition;
- name the main trade-off without drowning the decision in details;
- distinguish facts, assumptions, inference, and judgment when it matters;
- ask José only about material behavior, experience, scope, cost, risk, privacy, security, or difficult-to-reverse decisions.

The goal is to teach without patronizing and to make technical decisions understandable without pretending the technical details do not matter.

Detailed technical plans remain available for agent execution and optional inspection. Before planned work starts, José receives the intended outcome, the important sequence and decisions in natural-language logic, and any material control points. After the work finishes, José receives the result, the implemented logic, the evidence, and any meaningful difference from the agreed plan. This preserves control without requiring José to inspect code, scripts, commands, file-by-file tasks, or test syntax.

## AI-native product development

When AI behavior is central to Product value, product state, or a consequential decision, HAF activates a conditional [AI Product Development contract](core/contracts/ai-products.md). Before implementation, it explains in plain language what AI does, what deterministic software and the user control, the call or agent workflow, context and tools, failure and correction behavior, and the representative quality/latency/cost plan.

HAF recognizes single calls, prompt chains, parallel sectioning, routing, a single tool-using agent, orchestrator-workers, and evaluator–optimizer loops. It starts with the simplest credible baseline. Each extra stage, agent, hard schema, repair loop, or compatibility promise must name the current user decision or risk it serves and the evidence that justifies it.

AI may propose or select an allowed action. Deterministic software owns permissions, authoritative IDs and arithmetic, accepted state, and whether an action executes. Mocks may verify plumbing; when AI output is the central hypothesis, the prototype must also exercise the live model.

The contract extends Product, Designer, Architect, Engineer, QA, Reviewer, and Steward instead of adding an AI teammate. One bounded capability uses existing canonical artifacts. A project-wide `docs/high-agency/ai/` map appears only when several real AI capabilities create a navigation or reuse need.

## Install in Codex

The recommended installer adds both the plugin skills and the Codex custom-agent adapter. A marketplace-only install adds the skills but not the complete teammate experience.

```bash
git clone https://github.com/joseruicruz/high-agency-framework.git
cd high-agency-framework
python3 scripts/install.py audit --platform codex
python3 scripts/install.py install --platform codex --profile preserve
```

For a reversible HAF-only behavioral profile:

```bash
python3 scripts/install.py install --platform codex --profile clean --yes
```

The clean profile deactivates every Superpowers source it can manage where HAF replaces it: standalone skills are quarantined and configured third-party plugins are disabled. Reload Codex, then begin a **new session** so it resolves the updated skill and agent catalog. Try:

> “Use HAF to help me improve this product.”

The clean profile does not delete extensions. It quarantines standalone user skills and non-HAF custom agents, disables non-first-party plugin entries, preserves Codex system skills and first-party capability plugins, and writes a receipt that can restore the previous state. Read [installation details](docs/installation.md) before using it on another machine.

## Install in Claude Code

The same repository is also a native Claude Code plugin with skills, agents, and an Orchestrator default:

```text
/plugin marketplace add joseruicruz/high-agency-framework
/plugin install high-agency-framework@high-agency-framework
/reload-plugins
```

Claude uses Opus and Sonnet aliases so the adapter follows the latest allowed model in each family. Claude installation is packaged and validated, but the initial personal rollout is intentionally Codex-first.

## Project knowledge

HAF can create a predictable documentation layer inside any product repository:

```bash
python3 /path/to/high-agency-framework/scripts/haf.py init-project --root .
python3 /path/to/high-agency-framework/scripts/haf.py new-initiative "Checkout recovery" \
  --root . --track standard --rigor high \
  --artifacts product,evidence,experience,technical,plan,verification,outcome
```

Current project truth lives in `docs/high-agency/`. Initiative files are updated in place; Git preserves ordinary history. HAF creates an optional artifact only when it improves continuity, handoff, evidence, or safety. See [project knowledge](docs/project-knowledge.md).

## Repository architecture

```text
core/                 portable role, routing, artifact, and communication contracts
skills/               model-invoked HAF methods
agents/               Claude Code teammate definitions
adapters/codex/agents Codex teammate definitions
scripts/              installer, workspace helper, and validation
tests/                structural, installer, and behavioral contracts
docs/design/          approved design provenance
```

One core feeds both platform adapters. Platform behavior differs where the products differ; role ownership and framework behavior do not fork.

## Design boundaries

HAF deliberately does not provide:

- mandatory PRDs, architecture documents, QA gates, or universal TDD;
- an autonomous operator that merges, deploys, purchases, contacts users, or changes production;
- a committee of agents for every request;
- a mandatory AI architecture package, eval suite, or project-wide AI folder for incidental model use;
- automatic skill mutation from one bad outcome;
- duplicate Claude and Codex frameworks maintained by hand.

For uncertain, intermittent, recurrent, cross-system, consequential, or repeatedly misdiagnosed failures, HAF includes a selectively triggered `haf-systematic-debugging` method. Bounded defects with an evidenced cause stay in the normal Engineer workflow.

## Extending the team

Add or change a role through the canonical registry, role skill, both adapters, routing cases, and contract tests. The Orchestrator reads the registry instead of hard-coding every future teammate. See [extending HAF](docs/extending.md).

## Provenance

HAF uses original role and capability packages. It selectively adapts public methods instead of bundling entire third-party workflows. The research and source decisions are recorded in [third-party methods](THIRD_PARTY_METHODS.md) and the approved [design ledger](docs/design/design-ledger.md).

## Status

Version `0.1.4` is the current installable foundation. It is intentionally opinionated about ownership and evidence, but conservative about ceremony and autonomous action.

## License

MIT. See [LICENSE](LICENSE).
