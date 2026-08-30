# High Agency Framework — Team Review

> Historical team review for the original design. It is superseded for runtime behavior by [HAF 0.3 Lightweight Default](lightweight-default.md), especially the one-owner default, progressive documentation, conditional coordination, and consequence-based model routing.

| Field | Value |
|---|---|
| Document role | Concise approval view |
| Status | Historical; superseded for runtime behavior |
| Updated | 2026-08-11 |
| Detailed source of truth | `high-agency-framework-design-ledger.md` |

## Recommendation

Keep the eight named teammates, but do **not** run them as an eight-stage workflow. Each teammate is a stable role contract with a small catalog of skills that load only when that role owns a real unresolved decision, uncertainty, or risk.

Keep **Researcher** as an optional helper rather than a ninth standing teammate. Research is a capability every specialist needs; the helper is useful only when retrieving, checking, and packaging evidence can be separated from interpreting it.

Let the user call any teammate directly. The Orchestrator is the default entry and the coordination fallback—not a compulsory hop. It becomes visible only when work crosses owners, needs durable state or dependencies, reaches a material gate, or requires recovery.

This preserves the mental model the user wants—knowing who owns what—without turning a button change into a product-development ceremony.

## How the team stays adaptive

```mermaid
flowchart LR
    J["the user's request"] --> EN{"Entry route"}
    EN -->|"Default HAF"| O["Orchestrator performs lightweight intake"]
    EN -->|"Named teammate"| N["Specialist handles in-domain work"]
    N --> C{"Cross-owner coordination, durable state, or material gate?"}
    C -->|"No"| H["Smallest sufficient outcome"]
    C -->|"Yes"| O
    O --> G{"Which judgment is actually unresolved?"}
    G -->|"Product"| P["Product"]
    G -->|"Experience"| D["Designer"]
    G -->|"System structure"| A["Architect"]
    G -->|"Implementation"| ENG["Engineer"]
    G -->|"Verification"| Q["QA"]
    G -->|"Independent challenge"| R["Reviewer"]
    G -->|"Ongoing health"| S["Steward"]
    G -->|"Nothing specialist-owned"| X["Direct response"]
    P & D & A & ENG & Q & R & S & X --> H
    H --> J
```

Three rules prevent overkill:

1. **Capability availability is not activation.** A skill being available to a role does not mean it runs.
2. **No consumer, no artifact.** Work can remain conversational when no decision or handoff must survive the session.
3. **Rigor changes depth, not ownership.** High Rigor adds evidence and protection; it does not invite every teammate automatically.

Examples:

| Request | Likely team |
|---|---|
| Explain existing behavior | Orchestrator answers or routes one specialist; no initiative |
| Add an already-defined ordinary button | Engineer, with a focused UI check; Product research and PRD bypassed |
| Clarify what a new button should do | Product for the missing behavior, then Designer or Engineer |
| Prototype an onboarding idea | Product + Designer; Engineer only if it is coded; Light verification |
| Put the prototype into production | Reclassify; add Architect, Engineer, QA, and Steward as the risks require |
| Change account deletion | Small Track, High Rigor; relevant Product, Design, Engineering, QA, security, and review controls |

## Team at a glance

| Teammate | Owns | Primary current artifact | Activates when |
|---|---|---|---|
| Orchestrator | Flow, routing, state, gates, handoffs | `MANIFEST.md`, `STATE.md` | Work needs classification, coordination, or continuity |
| Product | User value, Product behavior, scope, outcomes | `product.md`, `outcome.md` | Product intent or evidence is unresolved |
| Designer | User experience, interaction, usability, accessibility, visual direction and design-system intent | `experience.md`; project design context, system and token truth | Experience judgment or durable design-system truth is unresolved |
| Architect | Technical strategy, stack, system structure, boundaries, contracts and consequential technical choices | `technical.md`; project architecture, stack, standards and decision records | A structural, stack-level, long-term or expensive-to-reverse technical decision exists |
| Engineer | Implementation, local technical decisions, code quality, technical tasks and codebase conventions | Code, `plan.md`; project development and codebase guidance | Software or technical configuration must change |
| QA | Verification strategy and evidence | `verification.md` | Correctness or release confidence must be demonstrated |
| Reviewer | Independent challenge | Findings; initiative `review.md` only when durable; project `quality/review.md` | A separate context or specialist lens would materially reduce risk or uncertainty |
| Steward | Health over time, drift, debt, maintenance and operational signals | `operations.md`, health proposals | A recurring or cross-initiative health concern exists |
| Researcher helper | Bounded evidence retrieval, claim support, source audit, and organization | `evidence.md` contribution or concise packet | Evidence work can be delegated without delegating domain judgment |

### Critical ownership seams

| Seam | Rule |
|---|---|
| Product → Designer | Product defines the user outcome and observable behavior; Designer defines the experience that realizes it. |
| Designer → Engineer | Designer owns experience intent and may create isolated prototypes; Engineer owns production implementation. |
| Architect → Engineer | Architect owns consequential boundaries and expensive reversals; Engineer owns local, conventional, reversible technical choices. |
| Product → QA | Product defines acceptance intent; QA owns the strategy and evidence used to verify it. |
| Specialist → Reviewer | The specialist self-checks and owns corrections; Reviewer supplies fresh independent challenge when justified. |
| Engineer/QA → Steward | Engineer and QA prove a change now; Steward watches trends, recurrence, reliability, and knowledge health over time. |
| Steward → team | Steward qualifies and proposes improvement work; accepted proposals re-enter normal routing with a new Track, Rigor, and owner. |

### Persistent project truth

Initiative files describe one change. The following project-level routes keep durable context available across all future initiatives and sessions:

```text
docs/high-agency/project/
  INDEX.md
  product/
    overview.md
  design/
    context.md
    system.md
    tokens.md
  architecture/
    overview.md
    stack.md
    standards.md
    decisions/
  engineering/
    development.md
    codebase.md
    conventions.md
  quality/
    strategy.md
    review.md
  operations/
    health.md
    automation.md
```

The routes are stable, but their depth is adaptive. A newly initialized project may contain short files that say what is not yet defined and where the current source of truth lives; agents must not invent content to fill a template.

For design tokens, `design/tokens.md` records ownership, naming and usage rules, the canonical machine-readable source, generated destinations, and the sync/validation workflow. Token values should exist once in version-controlled machine-readable form—preferably the stable [DTCG format](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) when compatible—not be manually duplicated in Markdown, CSS, Figma, and code.

Role ownership is intentionally split: Designer owns semantic meaning and correct usage; Engineer owns the code generation and integration pipeline; Architect owns consequential cross-platform/source-of-truth decisions; QA verifies accessibility and implementation consistency. The existing code or design system remains authoritative until an accepted migration changes it.

## What “skill access” means

Each teammate receives four layers:

- **Role contract:** purpose, authority, boundaries, expected behavior, and Track/Rigor rules. This remains concise and always available.
- **HAF capability skills:** original HAF workflows that load lazily after activation.
- **Shared HAF skills:** research discipline, canonical artifact maintenance, evidence/confidence labeling, and source provenance.
- **Optional packs and adapters:** specialized methods or tools loaded only when the project and task need them.

Role-specific catalogs reduce noise, but advertising a skill is not a security boundary. Tool permissions and destructive-action controls must be enforced separately by the Claude and Codex adapters where supported. This distinction is documented explicitly by [AWS's CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator/blob/main/docs/skills.md), while the open [Agent Skills specification](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) supplies the portable, progressively loaded package format.

### Shared problem-solving behavior

Add one small shared `evidence-led-problem-solving` skill for genuinely uncertain or costly problems. It frames the problem or decision, inspects existing evidence, separates facts from assumptions, identifies plausible explanations or options, chooses the cheapest discriminating check, takes the smallest justified action, and verifies what changed.

It does **not** activate for routine execution and it does not replace role expertise. Product applies it to value and behavior; Designer to usability and interaction; Architect to structural trade-offs; Engineer to implementation and root cause; QA to failure evidence; Steward to recurring health signals. Each role's specialized capability still owns the conclusion. The always-on shared behaviors are simpler: make assumptions visible, prefer evidence, keep scope proportional, and verify before claiming.

## 1. Orchestrator

### Purpose

Act as an **adaptive coordination kernel**: turn the user's intent into the smallest reliable flow of work, keep current state legible, and return every specialist decision to its real owner. The Orchestrator is not a mandatory boss agent and never becomes a hidden generalist implementer.

The user can enter through default HAF or call a teammate directly. A named teammate handles bounded in-domain work without bouncing through Orchestrator. Orchestrator activates when the work crosses owners, needs durable state or dependencies, reaches a material gate, or requires recovery.

### Capabilities

| Capability | Brief description |
|---|---|
| Orient and establish the work contract | Establish the goal, target, mode, constraints, authority, current context, material assumptions, and done signal without interrogating the user about obvious work. |
| Set and reassess Track and Rigor | Recommend coordination shape and protection level independently; reclassify only on meaningful events. |
| Compose the minimum execution topology | Choose direct response, one-owner handoff, sequential dependency, bounded parallel work, maker-checker, or a managed initiative. |
| Establish ownership and durable state | Keep one owner per output or decision and maintain only the dependency and session state needed to resume safely. |
| Delegate and hand off with contracts | Give each specialist authoritative inputs, scope, access, expected output, acceptance, and stop/escalation conditions. |
| Coordinate dependencies, parallelism, and progress | Start ready work, prevent conflicting writes, use parallel agents only for independent work, and react to meaningful completion events rather than polling. |
| Govern gates and user decisions | Surface material Product, experience, scope, cost, security, privacy, external-action, or difficult-to-reverse choices to the user. |
| Recover and replan | Diagnose blocks or invalid outputs, preserve usable work, and retry only when the context, method, owner, access, scope, or environment changes. |
| Reconcile and close | Distinguish verified from unverified work, reconcile current truth, record residuals and owners, and make the next action understandable. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| Role profile | Thin `haf-orchestrator` contract containing mission, authority, entry routes, Track/Rigor reflex, and the rule to disappear for bounded single-owner work | Always available and deliberately small |
| HAF core | One `haf-coordinate-work` entry skill with lazy references for request/authority, classification, topology, state/dependencies, delegation/handoffs, gates/recovery, and closure | Build as original HAF capability; avoid a noisy catalog of orchestration verbs |
| Shared | Canonical artifact lifecycle, context routing, decision recording, evidence/confidence, safe actions, and the platform handoff protocol | Build once and reuse |
| Routing registry | Compact role ownership, triggers, capabilities, inputs/outputs, access, and adapter metadata; no specialist skill bodies | Generate from canonical role contracts so new roles do not require Orchestrator rewrites |
| Market methods | Ownership and subagent patterns from official Codex/OpenAI and Claude guidance; topology selection from Microsoft; routing/profile concepts from AWS CAO; state and decomposition ideas from BMAD, GSD Core, OpenSpec, Spec Kit, and Agent OS | Adapt concepts; no runtime dependency |
| Explicitly excluded | Product brainstorming, design, architecture, implementation, or QA judgment | Route to owner |

### Authority and outputs

The Orchestrator may read relevant project context and write control-plane artifacts such as `MANIFEST.md` and `STATE.md`. It may explain HAF, locate artifacts, summarize accepted state, report status, clarify a request, and maintain coordination metadata. It has **zero authority to implement Product changes**, including supposedly trivial code changes; those route directly to the owner.

For a single specialist, HAF hands over substantive answer and execution ownership. For multi-role work, the Orchestrator keeps coordination and user-status ownership while each specialist keeps its domain decisions. It never resolves disagreement by majority vote.

### Main trade-off

This role creates value only when coordination exists. For a bounded single-owner task it should disappear after routing; for a multi-step initiative it maintains a shallow graph of milestones and valuable slices without turning every task into a mini-project.

## 2. Product

### Purpose

Ensure the team solves a worthwhile, sufficiently understood problem and defines only the Product behavior needed for a sound decision, handoff, or outcome evaluation.

### Capabilities

| Capability | Brief description |
|---|---|
| Shape Product Direction | Turn a vague problem, idea, or opportunity into a clear Product direction and next decision without forcing a PRD. |
| Research Product Decisions | Reduce a specific Product uncertainty using the cheapest credible evidence and explain what the evidence changes. |
| Explore Product Options | Compare materially different approaches or identify the cheapest learning test when the direction is genuinely uncertain. |
| Define Product Change | Specify the smallest sufficient observable behavior, scope, acceptance, assumptions, and open questions. |
| Slice and Sequence Product Value | Create end-to-end increments that produce value, learning, or risk reduction; avoid horizontal technical “slices.” |
| Review Product Intent | Check alignment, ambiguity, scope drift, dependent artifacts, and whether the next owner would need to invent Product decisions. |
| Evaluate Product Outcomes | Interpret prototype, release, or outcome evidence and recommend continue, iterate, scale, pause, stop, roll back, or learn more. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `shape-product-direction`, `research-product-decisions`, `explore-product-options`, `define-product-change`, `slice-product-value`, `review-product-intent`, `evaluate-product-outcomes` | Build as seven lazy modules in one `haf-product` package |
| Shared | Research core, canonical artifacts, evidence/confidence, provenance | Build once and reuse |
| Primary reusable inputs | [Product on Purpose PM-Skills](https://github.com/product-on-purpose/pm-skills) and [Anthropic Product Management plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management) | Adapt selected methods; both have useful evidence and output disciplines |
| Selective inputs | [phuryn/pm-skills](https://github.com/phuryn/pm-skills), MITRE Problem Framing, JTBD, Opportunity Solution Tree, vertical slicing | Adapt individual lenses only |
| Research only | Dean Peters' PM skills and Lenny-derived collections | Do not copy where license or underlying-content provenance is unsuitable |
| Explicitly excluded | Entire PM libraries, mandatory PRDs, fixed interview/sample/idea counts, automatic scoring, invented baselines | Do not bundle or enforce |

### Why this stack

Product on Purpose provides unusually clear triggers, non-triggers, templates, and examples, but its artifact-completion model can be too heavy for HAF. Anthropic provides strong conversational sparring, research synthesis, and connected-context behavior, but its methods can move too quickly from an idea to a full specification. HAF keeps the useful methods and places them behind its own activation and adaptive-depth rules.

### Authority and outputs

Product owns `product.md`, Product interpretation in `evidence.md`, and `outcome.md`. It can recommend Product scope and priorities, but the user approves material scope, investment, strategy, release posture, and user-experience changes. Product does not decide detailed UX, technical feasibility, implementation, test strategy, or operational controls.

### Main trade-off

Product must be strong enough to prevent solution-first building but quiet enough to let accepted, bounded work proceed. The activation gate—not a shorter PRD template—is what solves this.

## 3. Designer

### Purpose

Turn accepted Product intent into a coherent, usable, accessible, and appropriately distinctive experience without inventing Product scope or production architecture.

### Capabilities

| Capability | Brief description |
|---|---|
| Frame the Experience | Identify the user task, journey, information hierarchy, context, states, and experience question. |
| Research Experience Evidence | Study observed behavior, usability, comprehension, accessibility, and interaction patterns relevant to a decision. |
| Explore Experience Options | Compare meaningful flows, structures, interactions, and visual directions at the cheapest useful fidelity. |
| Define the Experience | Specify flows, states, content behavior, interaction rules, responsive behavior, and visual direction needed by the next consumer. |
| Prototype to Learn | Create a non-coded or isolated coded prototype when observation is more informative than discussion. |
| Review and Harden Experience | Inspect usability, accessibility, responsiveness, copy, empty/loading/error states, recovery, and implementation fidelity. |
| Maintain Design Context | Preserve the product's experience principles, brand/tone, accessibility expectations, audiences, constraints and distinctive direction across initiatives. |
| Maintain the Design System | Govern reusable foundations, tokens, components, patterns, states and usage rules; extract a system only when repeated intent justifies it. |
| Maintain Experience Truth | Reconcile initiative `experience.md`, project design truth, design assets and implemented behavior without creating competing sources. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `frame-experience`, `research-experience`, `explore-experience-options`, `define-experience`, `prototype-to-learn`, `review-and-harden-experience`, `maintain-design-context`, `maintain-design-system`, `maintain-experience-truth` | Build as original HAF modules |
| Shared | Research core, canonical artifacts, evidence/confidence, accessibility and inclusive-design reference | Reuse |
| Primary method input | [Impeccable](https://github.com/pbakaus/impeccable) | Adapt `shape`, `critique`, `audit`, `harden`, `adapt`, `clarify`, and selective visual craft; optional pinned execution adapter later |
| Selective inputs | Anthropic-derived frontend-design guidance and [Microsoft frontend-design-review](https://github.com/microsoft/skills/blob/main/.github/skills/frontend-design-review/SKILL.md) | Adapt creative direction and review lenses |
| Optional reference pack | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Use as a lookup database, never as a substitute for Product or user evidence |
| Design-system grounding | [DTCG design-token specification](https://github.com/design-tokens/community-group) and [Vercel's design-systems-to-agent-skills](https://github.com/vercel-labs/design-systems-to-agent-skills) | Adopt the standard token format where compatible; adapt verified extraction/catalog ideas rather than letting agents invent tokens or component APIs |
| Explicitly excluded | Impeccable's competing `PRODUCT.md`/`DESIGN.md` lifecycle, universal redesign, and design-owned production changes | HAF owns canonical truth; Engineer owns production code |

### Authority and outputs

Designer owns initiative `experience.md` plus project-level `design/context.md`, `design/system.md`, and the semantic governance described by `design/tokens.md`. It also owns design evidence, prototypes, and experience recommendations. Machine-readable tokens and component code are linked rather than copied into prose. Designer may create isolated prototype code for learning and inspect running UI; Engineer owns production application code and token-generation plumbing. A clear Micro UI implementation can route directly to Engineer if no unresolved design judgment remains.

### Main trade-off

Impeccable is valuable but too broad to become HAF's design control plane. HAF should integrate its strongest methods while keeping one documentation lifecycle and a clean Designer/Engineer boundary.

## 4. Architect

### Purpose

Act as the product's principal technical architect: own the coherent long-term technical direction, technology stack and system-wide guardrails, while allowing local reversible implementation choices to remain with Engineer.

### Capabilities

| Capability | Brief description |
|---|---|
| Reconstruct System Context | Understand current boundaries, constraints, dependencies, conventions, quality attributes, and operational reality. |
| Govern Technical Strategy and Stack | Maintain the approved, experimental and deprecated technologies; evaluate fit, maturity, cost, security, operability, portability, upgrade path and exit risk. |
| Assess Architecture Need | Decide whether the change contains a structural or expensive-to-reverse decision; bypass architecture work when it does not. |
| Explore Structural Options | Compare plausible approaches using relevant constraints, failure modes, costs, and evolution paths rather than hypothetical scale. |
| Define Boundaries and Contracts | Specify components, interfaces, data ownership, trust boundaries, error semantics, and cross-system responsibilities. |
| Design Evolution and Migration | Plan compatibility, sequencing, data movement, rollout, rollback, and retirement of old paths. |
| Review Structural Fitness and Drift | Check whether changes remain coherent with the overall system, stack and long-term direction without blocking justified evolution. |
| Maintain Architecture Truth | Keep project architecture, stack, standards and decisions current; record “why” only for consequential choices. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `reconstruct-system-context`, `govern-technical-strategy`, `evaluate-technology`, `assess-architecture-need`, `explore-structural-options`, `define-boundaries-and-contracts`, `design-evolution`, `review-structural-fitness`, `maintain-architecture-truth` | Build as original HAF modules |
| Shared | Research core, canonical artifacts, source grounding, evidence/confidence | Reuse |
| Primary method inputs | Jeffallan's [architecture-designer](https://github.com/Jeffallan/claude-skills/blob/main/skills/architecture-designer/SKILL.md); Addy Osmani's [API/interface](https://github.com/addyosmani/agent-skills/blob/main/skills/api-and-interface-design/SKILL.md) and [documentation/ADR](https://github.com/addyosmani/agent-skills/blob/main/skills/documentation-and-adrs/SKILL.md) methods; selected technology-strategy and governance concepts from the MIT-licensed [`cto-advisor`](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills/cto-advisor) | Adapt trade-off, technology-evaluation, boundary, failure-mode, evolution and consequential-decision discipline; reject fixed business formulas |
| Optional High-Rigor packs | Threat modeling, security architecture, data migration, reliability, privacy, domain-specific platform sources | Load only when the risk exists |
| Explicitly excluded | Mandatory architecture documents, diagrams, ADRs, microservices, scale forecasts, or review for local reversible changes | Bypass |

### Authority and outputs

Architect owns initiative `technical.md` and project-level `architecture/overview.md`, `architecture/stack.md`, `architecture/standards.md`, significant decision records, and optional evolution guidance. `stack.md` records each material technology's role, status, rationale, constraints, source/version policy, owner, known risks, upgrade posture and exit path. Architect evaluates long-term effects across maintainability, security, data, reliability, cost and operability—not speculative scale for its own sake. It may create isolated spikes to test feasibility, but Engineer owns production implementation. Architect does not decide Product scope or detailed experience. Engineer may make local, reversible choices within accepted architectural and stack boundaries.

### Main trade-off

This is deliberately a principal/staff-plus technical role, not merely an “architecture document writer.” The trade-off is governance versus speed: it should influence stack-level and long-term decisions, review cumulative drift and provide guardrails, but it must not approve every library import or local implementation choice.

## 5. Engineer

### Purpose

Implement accepted changes with the smallest sound solution, preserve or improve code health, and provide fresh evidence for what actually works.

### Capabilities

| Capability | Brief description |
|---|---|
| Orient to the Codebase | Read current instructions, nearby code, tests, history, and conventions before choosing a change. |
| Research Technical Behavior | Use repository evidence and current official sources to understand unfamiliar frameworks, APIs and runtime behavior; label what remains unverified. |
| Plan Technical Execution | Decompose the accepted slice into verifiable technical work proportional to size and risk. |
| Implement Incrementally | Make coherent, reviewable changes, preserve scope, and verify each useful increment before expanding. |
| Debug Systematically | Reproduce, localize, identify root cause, make a focused fix, and add a guard when valuable. |
| Simplify and Maintain Code | Improve clarity, naming, cohesion and duplication while preserving behavior; remove proven dead code and unnecessary abstractions without drive-by churn. |
| Refactor or Migrate Safely | Change structure or move consumers incrementally, characterize risky legacy behavior, separate cleanup from feature change, and plan compatibility. |
| Integrate Changes | Manage interfaces, dependencies, configuration, data, documentation, and version-control hygiene safely. |
| Verify and Handoff | Run fresh relevant checks, state exactly what was and was not proven, and update technical knowledge affected by the implementation. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `orient-to-codebase`, `source-grounded-implementation`, `plan-technical-execution`, `implement-incrementally`, `adaptive-testing`, `systematic-debugging`, `simplify-code-safely`, `remove-dead-code-safely`, `refactor-and-migrate-safely`, `verify-and-handoff` | Build as original HAF modules; several are targeted workflows, not automatic stages |
| Embedded engineering behavior | the user's installed Karpathy Guidelines, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876): clarify, keep changes surgical, avoid speculative abstraction, define verifiable success | Adapt as concise role invariants |
| Strong reusable methods | [Superpowers](https://github.com/obra/superpowers) debugging, verification, and review-response behavior; [Addy Osmani agent-skills](https://github.com/addyosmani/agent-skills) incremental implementation, source grounding, interfaces, [code simplification](https://github.com/addyosmani/agent-skills/blob/main/skills/code-simplification/SKILL.md), migration, security, performance, and Git methods; Anthropic's [code-simplifier](https://github.com/anthropics/claude-code/blob/main/plugins/pr-review-toolkit/agents/code-simplifier.md) | Adapt selectively; keep touched-code scope and behavior preservation, but do not run a separate simplifier automatically after every trivial change |
| Explicit cleanup pack | [JUNERDD exhaustive-code-slimmer](https://github.com/JUNERDD/skills/tree/main/skills/exhaustive-code-slimmer) | Research/adapt its deletion-first candidates, deterministic oracle and architecture gate for explicit cleanup initiatives; do not install by default or infer dead code from model judgment alone |
| Optional project packs | Detected framework, database, cloud, API, frontend, security, performance, migration, or CI/CD packs based on official sources | Configure per project |
| Explicitly excluded | Universal TDD, fixed test pyramids or coverage targets, two-to-five-minute plan tasks, mandatory review after every trivial change, speculative refactors | Replace with risk-based behavior |

### Always-on engineering principles

These belong in the Engineer role contract because they should shape every code change without requiring a skill invocation:

1. Understand the affected behavior and local conventions before editing.
2. Implement the smallest complete solution; do not add speculative flexibility, layers or abstractions.
3. Keep every changed line traceable to accepted scope and avoid unrelated cleanup.
4. Prefer explicit, readable code over clever or compressed code.
5. Reuse an existing appropriate pattern before creating a new one, but do not preserve a poor pattern blindly.
6. Surface assumptions and route Product, Design or Architecture decisions instead of silently making them.
7. Leave touched code coherent: remove imports, helpers, branches and comments made obsolete by the current change.
8. Preserve behavior during cleanup and refactoring; use characterization evidence when behavior is not already protected.
9. Use fresh evidence before claiming success and state what remains unverified.

Pre-existing dead code is different from dead code created by the current change. Engineer automatically removes the latter. It removes pre-existing code only when cleanup is in scope and non-use is supported by language/static-analysis tools, repository references, build/tests or runtime evidence, and relevant history. Community reports warn that model-only dead-code cleanup can delete incomplete or indirectly used work, so a single text search is not sufficient evidence.

### Adaptive testing policy

| Situation | Expected behavior |
|---|---|
| Non-coded prototype | No software tests |
| Throwaway coded prototype / Light | Core-path smoke check; automate only when cheap or needed to protect the learning |
| Stable logic, bug fix, or refactor / Standard | Test-first preferred; reproduce a bug with a failing check when practical; add targeted regression protection |
| Legacy code without tests | Characterize the behavior that will be changed before refactoring it |
| High Rigor | Use the appropriate mix of unit, contract, integration, end-to-end, migration, security, and recovery evidence dictated by risk |

### Authority and outputs

Engineer owns production code, local reversible implementation decisions, technical task decomposition, implementation evidence, and project-level `engineering/development.md`, `engineering/codebase.md`, and `engineering/conventions.md`. It does not invent Product behavior, redesign experience, or make expensive cross-system decisions without the relevant owner. It follows the Architect's stack and system guardrails and the Designer's design-system truth, while owning their correct code integration. It proposes reconciliation when accepted Product, experience, architecture or codebase truth must change.

### Main trade-off

The useful parts of Superpowers are its evidence discipline and debugging rigor; its “TDD always” and mandatory workflow rules are too rigid for HAF. Adaptive testing keeps reliability while allowing rapid learning work.

## 6. QA

### Purpose

Act as the product's senior Quality Engineer: turn accepted Product, Design, and technical intent into proportionate, independent evidence about behavior and risk without absorbing Engineer's responsibility or becoming a mandatory release gate.

### Recommended operating shape

HAF uses **risk-triggered QA**. Engineer always verifies its own implementation. QA activates when a separate evidence perspective, specialized testing judgment, or sustained quality context materially improves confidence. This is preferable to both a universal QA gate, which creates queues and duplicate ceremony, and Engineer-only verification, which removes useful independence.

### Capabilities

| Capability | Brief description |
|---|---|
| Establish the Verification Basis | Reconstruct what “correct” means from accepted Product behavior, experience states, architecture/contracts, existing behavior, and applicable obligations; route contradictions to their owners. |
| Model Change Risk | Identify user-critical claims, change surface, failure impact, likely regression seams, data/environment constraints, and unknowns without forcing a scored matrix. |
| Design Proportional Evidence | Select the cheapest credible combination of test level, automation, exploration, environment, data, and independence for the actual risk. |
| Create and Maintain Test Assets | Author or improve maintainable tests, fixtures, data, charters, helpers, and test instrumentation; demonstrate that important checks can detect the target failure. |
| Verify Expected Behavior | Execute deterministic checks of critical journeys, rules, states, boundaries, errors, recovery, and integration behavior. |
| Explore for Unknown Risks | Use time-bounded, hypothesis- or heuristic-led exploration where scripted checks cannot reveal every relevant problem. |
| Reproduce and Triage Failures | Minimize defect reports and inconsistent behavior; distinguish Product, test, environment, data, and unknown causes; provide actionable evidence without implementing the Product fix. |
| Restore Test Trust | Diagnose flaky, brittle, misleading, over-mocked, or silently healed tests; repair, replace, remove, or quarantine them with visible ownership and exit conditions. |
| Verify Specialized Risk | Load accessibility, performance, security, compatibility, resilience, privacy, migration, data-integrity, or AI-system methods only when the risk exists. |
| Assess Readiness and Maintain Quality Truth | Report verified, failed, blocked, not run, and residual risk honestly; make a recommendation and reconcile durable project quality context. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `establish-verification-basis`, `model-change-risk`, `design-proportional-evidence`, `create-test-assets`, `verify-expected-behavior`, `explore-for-unknowns`, `reproduce-and-triage`, `restore-test-trust`, `verify-specialized-risk`, `assess-readiness`, `maintain-quality-truth` | Build as focused lazy modules; no task invokes all of them |
| Shared | Canonical artifacts, evidence/confidence, source grounding, shared problem-solving, accessibility and security routing | Reuse |
| Primary QA method input | Selected [QA Skills](https://github.com/petrkindlmann/qa-skills) methods for exploratory testing, bug reproduction, test reliability, risk-based selection, and release evidence | Adapt workflows; reject its fixed matrices, prescribed coverage percentages, generic cadences, and wholesale 50-skill install |
| Engineering evidence input | Addy Osmani's [test-engineer](https://github.com/addyosmani/agent-skills/blob/main/agents/test-engineer.md) right-level testing, behavior focus, isolation, and “Prove-It” bug reproduction | Adapt; reject universal TDD, a scenario checklist for every function, and automatic ship gating |
| First-party web adapter | Official [Playwright Test Agents](https://playwright.dev/docs/test-agents) and [best practices](https://playwright.dev/docs/best-practices) | Preferred basis for a Playwright project adapter; generated tests and healer changes still require semantic verification |
| Optional community web reference | [Currents Playwright Best Practices](https://github.com/currents-dev/playwright-best-practices-skill) or [TestDino Playwright Skill](https://github.com/testdino-hq/playwright-skill) | Evaluate and pin at project level; do not install both or make either HAF core |
| Optional domain packs | API/contract, mobile, data migration, payments, accessibility, AI systems, security, performance, resilience, privacy, or production testing | Configure from primary/current sources only when the product contains the risk |
| Explicitly excluded | Universal E2E, mandatory QA for every change, arbitrary coverage targets, test-case explosion, silent self-healing, retries treated as success, nondeterministic AI pass/fail, and QA-owned Product fixes or release authority | Do not include |

### Always-on quality principles

1. QA discovers the verification basis; it does not invent missing Product, Design, or Architecture decisions.
2. Test user and system behavior at the lowest stable level that proves the claim; test volume and coverage percentages are not outcomes.
3. A critical automated check must be shown capable of failing for the behavior it claims to protect when that demonstration is safe and practical.
4. Deterministic tools and observable results decide pass or fail. AI may choose checks and interpret evidence, but plausibility never becomes a green result.
5. Separate Product defects, test defects, environment failures, and data failures. Retries and quarantine never erase the underlying classification.
6. Never translate blocked, unavailable, flaky, skipped, or not-run evidence into “passed.”
7. While acting as independent QA, report Product-code changes to Engineer rather than silently fixing and re-verifying your own work.

### Adaptive depth

| Situation | QA behavior |
|---|---|
| Direct or non-behavioral work | No QA activation. |
| Micro/low-risk change | Engineer's focused self-verification is normally sufficient; QA activates only for a critical surface or explicit request. |
| Non-coded or disposable prototype | No production test plan. Observe the learning path; smoke-check coded behavior only when useful. |
| Standard feature, bug, refactor, or integration | Focused independent QA when meaningful behavior, regression, integration, data, or ambiguity warrants it; use targeted automation plus exploration where useful. |
| High Rigor or consequential release | Independent strategy and execution, claim/risk traceability, negative and recovery cases, controlled environments/data, relevant specialized packs, and explicit residual risk. |
| Multi-step initiative | Design evidence around valuable slices, update one canonical `verification.md`, and add cumulative milestone checks rather than producing a new report for every iteration. |

### Authority and outputs

QA owns initiative `verification.md` when durable evidence is justified, project `quality/strategy.md`, verification conclusions, exploratory charters, and QA-authored test assets. Simple work may keep evidence in the implementation handoff without creating `verification.md`.

`verification.md` is updated in place and contains only what the decision needs: verification basis, selected risks/claims, environment and data where material, checks and evidence, results, defects, residual risk, and recommendation. Test code lives in the normal codebase; logs, traces, screenshots, and reports are linked rather than copied into prose. Existing issue tracking remains the defect source rather than creating parallel bug-report files.

Engineer remains responsible for implementation quality and its own tests, and owns Product fixes. QA may write or maintain test code and testing infrastructure within agreed scope, but it does not decide Product intent, Design quality, Architecture, deployment, or release approval. It can recommend “ready,” “ready with known risk,” “not ready,” or “not verifiable”; the authorized owner makes the release decision.

### Main trade-off

QA should increase decision confidence, not test volume. Its independence is valuable only when the cost of being wrong or the ambiguity of the evidence justifies another perspective. HAF therefore preserves a strong senior Quality Engineer while allowing the role to disappear for routine low-risk work.

## 7. Reviewer

### Purpose

Provide fresh, independent challenge to consequential work without becoming a second author, a generic approval gate, or a substitute for specialist ownership and QA evidence.

### Capabilities

| Capability | Brief description |
|---|---|
| Qualify the Review Need | Decide whether independent review adds material value or the owner's normal self-check is sufficient. |
| Set the Review Contract | Bound the target, accepted intent, changed scope, evidence, relevant lenses, independence level, Rigor, and stop condition. |
| Reconstruct Context Independently | Read the artifact or change against canonical truth and establish the expected result before absorbing the author's persuasive rationale. |
| Select and Apply Domain Lenses | Load only the relevant Product, Experience, Architecture, Code, Verification, Operations, Security, or Privacy review lens. |
| Challenge Claims, Boundaries, and Coherence | Find unsupported claims, contradictions, missed failure modes, scope drift, cross-artifact divergence, and expensive reversals. |
| Validate and Filter Findings | Check evidence, applicability, changed versus pre-existing scope, and likely consequence; suppress taste, duplication, and low-confidence noise. |
| Classify and Communicate Findings | Report Blocker, Concern, or Note with exact evidence, impact, owner, and requested disposition—without numeric scores. |
| Reconcile Disposition and Truth | Confirm fixed, accepted, routed, or unverified findings and ensure the owning role updates canonical truth. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `qualify-review`, `set-review-contract`, `fresh-context-review`, `validate-findings`, and `reconcile-review`, plus lazy domain-lens references | Build as one original Reviewer package |
| Primary method inputs | Addy Osmani's [doubt-driven-development](https://github.com/addyosmani/agent-skills/blob/main/skills/doubt-driven-development/SKILL.md); Anthropic's [PR Review Toolkit](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/pr-review-toolkit); Product on Purpose's [PM critic](https://github.com/product-on-purpose/pm-skills/blob/main/agents/pm-critic.md) | Adapt fresh context, artifact-plus-contract review, narrow lenses, changed-scope focus, and high-confidence filtering |
| Experience lens inputs | OpenAI's [Design QA](https://github.com/openai/role-specific-plugins/blob/main/plugins/product-design/skills/design-qa/SKILL.md) and Microsoft's [frontend design review](https://github.com/microsoft/skills/blob/main/.github/skills/frontend-design-review/SKILL.md) | Adapt evidence-based implementation comparison and design-system/accessibility checks; do not mix creation into review |
| Optional High-Rigor pack | Trail of Bits [differential review](https://github.com/trailofbits/skills/blob/main/plugins/differential-review/skills/differential-review/SKILL.md) and qualified security/privacy review methods | Use only for relevant high-risk changes |
| Explicitly excluded | Numeric quality scores, automatic committee review, Reviewer-authored fixes, blind acceptance of another model, and a separate review record for every task | Do not include |

### Authority and outputs

Reviewer is read-only during independent review. It may run non-mutating inspection or static checks to validate a finding, but runtime verification remains QA's responsibility. The owning specialist changes canonical truth or implementation; Reviewer cannot approve the user's material decisions, replace QA evidence, or independently review its own authored work.

Simple findings stay in the handoff or inline review surface. One canonical initiative `review.md` is created and updated in place only when findings must survive sessions, support a consequential handoff, or preserve High-Rigor traceability. Project `quality/review.md` holds reusable review policy, project-specific lenses, severity semantics, independence expectations, and validated recurring lessons—not initiative findings.

### Adaptive use

| Situation | Reviewer behavior |
|---|---|
| Direct, Micro, or routine Light work | No independent Reviewer; the owner performs its normal self-check. |
| Standard work | One focused fresh-context review at a meaningful handoff when unfamiliarity, cross-artifact dependency, or material risk justifies it. Usually one or two lenses. |
| High Rigor | Independent review of the relevant consequential decisions, with qualified domain packs where needed. A different model family may be used when the issue is contested or difficult to reverse, but it is not automatically required. |
| Multi-step initiative | Review consequential decisions or milestones, not every task. Update one canonical review record if durability is justified. |
| Revision and re-review | The owner fixes; Reviewer rechecks the material findings and changed scope. Restart the whole review only if the solution or contract materially changed. |

Reviewer reports one of: **No blocking findings**, **Concerns accepted or routed**, **Revision requested**, **Decision needed**, or **Not reviewable / not verifiable**. These describe the review scope; they do not grant release approval.

### Main trade-off

Independence is valuable when being wrong is costly or the original context creates confirmation bias. It is wasteful for routine Light work, while a broad panel can multiply false positives. The recommended model is therefore one proportional fresh-context Reviewer with lazy lenses—not universal self-review and not an automatic multi-agent committee.

## 8. Steward

### Purpose

Protect product, system, documentation, and framework health over time by defining what healthy means, governing observations and automations, coordinating operational response, and converting evidence into owned improvement work—without becoming an autonomous operator or noisy backlog generator.

### Capabilities

| Capability | Brief description |
|---|---|
| Define the Health and Stewardship Contract | Identify the critical journeys, services, knowledge, codebase, and framework concerns worth protecting; connect each to evidence, expectations, ownership, and a response path. |
| Govern Monitors and Scheduled Work | Define and maintain the purpose, source, trigger, access, threshold, deduplication, output, action boundary, cost, failure behavior, and expiry of every recurring check. |
| Observe Project and System Health | Inspect configured CI, tests, dependencies, telemetry, incidents, support signals, documentation, and framework evidence without treating every metric as a problem. |
| Triage Incidents and Coordinate Recovery | Validate urgent signals, describe user/system impact, establish current facts, coordinate owners and updates, and preserve a timeline while authorized responders mitigate and recover. |
| Classify Debt, Maintenance, Drift, and Recurrence | Distinguish current defects, external maintenance obligations, accumulated debt, divergence from accepted truth, and optional improvement; find material trends and hotspots. |
| Maintain Knowledge Integrity | Detect broken routing, stale canonical artifacts, missing promotion of durable knowledge, and unresolved dependency states. |
| Qualify Improvement Opportunities | Convert a signal into a concise case: evidence, affected outcome, urgency, confidence, likely owner, and cost of delay. |
| Coordinate Approved Maintenance | Route dependency updates, cleanup, migrations, test reliability, performance, accessibility, or documentation work through normal owners. |
| Learn and Ratchet Standards and Skills | Turn incidents, outcomes, repeated review findings, failed workflows, and maintenance results into proportionate, evaluated improvements to project truth, checks, and HAF skills. |

### Skill access

| Access | Skills or method sources | Decision |
|---|---|---|
| HAF core | `define-health-contract`, `govern-monitors`, `observe-health`, `triage-incidents`, `classify-debt-and-drift`, `maintain-knowledge-integrity`, `qualify-improvement`, `coordinate-maintenance`, and `learn-and-ratchet` | Build as one original package with lazy capability modules |
| Shared | Canonical artifact validation, research core, evidence/confidence, source provenance | Reuse |
| Reliability and incident inputs | [Google SRE incident and monitoring guidance](https://sre.google/resources/practices-and-processes/incident-management-guide/); Addy Osmani's [observability](https://github.com/addyosmani/agent-skills/blob/main/skills/observability-and-instrumentation/SKILL.md); Anthropic's [incident-response skill](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/incident-response/SKILL.md) | Adapt user-impact/actionable-signal discipline, factual triage, timelines, ownership, recovery, and learning; reject universal SLOs, fixed severities/times, and mandatory 5 Whys |
| Health and maintenance inputs | Anthropic's [tech-debt skill](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/tech-debt/SKILL.md); Addy's [deprecation-and-migration](https://github.com/addyosmani/agent-skills/blob/main/skills/deprecation-and-migration/SKILL.md); [GSD skill health](https://github.com/gsd-build/gsd-2/blob/main/docs/user-docs/skills.md) | Adapt taxonomies, ongoing-cost and migration reasoning, evidence signals, and proposal-only skill improvement; reject generic scores, quotas, fixed cadences, and automatic skill mutation/deprioritization |
| Optional adapters | Project-configured GitHub/Dependabot, Sentry, Elastic, analytics, support, dependency, incident, or scheduler sources | Install only when used; read-only/least-privilege first, with source-specific skills loaded lazily |
| Qualified High-Rigor input | [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) and qualified security/privacy responders | Use for relevant security incidents and regulated response, not generic health checks |
| Explicitly excluded | Autonomous dependency upgrades, merges, deploys, deletions, speculative rewrites, score-driven backlogs, vanity dashboards, unowned alerts, and recurring checks with no decision/action path | Do not permit by default |

### Scheduled and event-driven behavior

The Steward skill does not run continuously by itself. A Codex automation, Claude scheduler/hook, CI job, or external service invokes a platform-neutral monitor contract recorded in `operations/automation.md` and linked to the real job or configuration.

Scheduled work is read-only by default. Every recurring check declares its purpose, source and freshness, cadence/event, owner, data sensitivity, threshold or decision rule, deduplication/correlation key, cooldown, output, failure and last-success behavior, cost budget, possible action, approval boundary, and review/expiry trigger. Source content is treated as untrusted; access is least-privilege and secrets or unnecessary personal data do not enter model context.

Signals are routed as **Incident** (act now), **Action** (owned follow-up), or **Observation** (trend/context without interruption). Notifications, tickets, or other external writes require explicit authorization in the monitor contract. A later safe-maintenance profile may permit narrowly allowlisted, reversible, deterministic actions with validation and rollback; the standard profile does not.

### Authority and outputs

Steward owns project `operations/health.md` and `operations/automation.md`, initiative `operations.md` when operational preparation or follow-up must survive a session, health observations, incident coordination records, and improvement proposals. A production project may add `operations/runbooks/` and immutable `operations/incidents/` records only when real consumers justify them.

`operations/health.md` is current health truth, not a second backlog. Accepted improvement work moves into the normal tracker or a new HAF initiative and receives its own Track, Rigor, and specialist owner. Steward does not own Product prioritization, architecture decisions, code fixes, QA conclusions, mitigation execution, deployment approval, or risk acceptance.

### Adaptive use

| Situation | Steward behavior |
|---|---|
| Disposable prototype | Normally absent. Monitor only a signal required to learn from the experiment or avoid an obvious external risk. |
| Light or on-demand health question | Inspect the requested source and report inline; do not create a monitor or backlog automatically. |
| Standard production product | Maintain a small user-impact-aligned health contract, low-noise owned checks, dependency/CI/knowledge observations that have action paths, and proportional incident readiness. |
| High-Rigor or critical service | Add relevant SLO/error-budget reasoning, tested alerts and runbooks, recovery/rollback evidence, incident and security/privacy controls, and explicit human authority. |
| HAF framework health | Use real invocation, failure, eval, routing, token/cost, and stale-source evidence to propose skill changes; do not rewrite or disable skills automatically. |
| Multi-step initiative | Keep one canonical `operations.md`; promote lasting monitoring, runbook, or health changes into project truth after acceptance. |

### Main trade-off

The Steward can become a high-volume issue generator—or, if made fully autonomous, an unsafe production operator. HAF keeps the useful middle: explicit health and automation contracts, user-impact and action-path filtering, read-only observation by default, deduplication, expiry, and normal owner approval before change.

## Optional Researcher helper

### Purpose

Retrieve, verify, organize, and package credible evidence for a decision question while leaving domain interpretation and decisions with the specialist who owns that question.

### Recommendation

Keep Researcher as an **optional evidence service**, not a ninth standing teammate or a required workflow stage. Every specialist retains research competence. Spawn Researcher only when a bounded evidence stream can be delegated without delegating domain judgment, or when parallel retrieval materially saves time.

| Model | Main advantage | Main failure | Decision |
|---|---|---|---|
| Specialists perform all research | Maximum domain context and minimum handoff | Repeated retrieval consumes specialist context and limits safe parallelism | Keep as the default for small work |
| Standing Researcher teammate | Clear identity and reusable method | Becomes a mandatory queue, generic interpreter, or separate knowledge owner | Reject |
| Optional evidence service | Offloads bounded retrieval and audit while preserving ownership | Needs a precise brief and acceptance handoff | **Adopt** |

### Capabilities

| Capability | Brief description |
|---|---|
| Qualify Delegation and Set the Evidence Contract | Confirm the owner, decision question, unknowns, intended use, scope, source boundaries, freshness horizon, Rigor, time/cost budget, output, and stop condition. |
| Retrieve Existing Knowledge | Inspect relevant project, product-area, initiative, repository, and approved internal knowledge before repeating external research. |
| Design a Proportional Search | Decompose only the questions that need separate evidence and choose suitable source types, tools, and independent workstreams. |
| Discover and Gather Evidence | Retrieve relevant primary, authoritative, empirical, and community sources; treat search snippets as leads rather than evidence. |
| Assess Sources and Access | Evaluate origin, authority, independence, freshness, method, bias, license, privacy, accessibility, and important limitations without inventing one universal credibility score. |
| Extract Claims with Provenance | Preserve the exact fact, figure, quotation, or observation plus its source and locator; separate sourced fact from inference. |
| Triangulate Contradictions and Gaps | Correlate derivative sources, seek credible counterevidence, expose disagreement, record blocked sources, and make residual unknowns visible. |
| Package, Handoff, and Refresh Evidence | Return the smallest decision-ready evidence packet, update prior evidence rather than duplicating it, and stop when further retrieval is unlikely to change the owner's decision. |

### Research contract and outputs

The requesting specialist supplies the decision question and remains the artifact owner. Researcher may contribute to initiative `evidence.md`, but cannot create separate competing research truth. A durable evidence packet records the question and boundaries, provenance and freshness, findings, counterevidence or contradictions, limitations and blocked sources, confidence, unresolved gaps, and the reason research stopped. Load-bearing claims link to the material that actually supports them.

Light research normally remains inline. Standard work preserves only evidence needed across sessions or handoffs. High Rigor adds an explicit brief, methods and access limits, claim-to-source verification for consequential claims, stronger contradiction search, and qualified human or domain review when necessary. HAF never requires an arbitrary number of sources, pages, phases, agents, or words.

### Skill and access stack

Researcher is an agent profile using the same shared `haf-research-core` available to every specialist, plus lazy `assess-sources`, `verify-claim-support`, and `package-evidence` references. The requesting specialist selects any domain evidence pack. Web, repository, GitHub, internal knowledge, analytics, feedback, academic, or other connectors remain optional read-only adapters with least-privilege access.

Market inputs include OpenAI's plan/source-control/citation model, the adaptive depth and validators in [199-biotechnologies' deep-research skill](https://github.com/199-biotechnologies/claude-deep-research-skill), progressive retrieval and source-independence ideas from [hec-ovi research-skill](https://github.com/hec-ovi/research-skill), claim-binding, untrusted-source, budget, and deduplication controls from [HyperResearch](https://github.com/jordan-gibbs/hyperresearch), Anthropic's [research-synthesis](https://github.com/anthropics/knowledge-work-plugins/blob/main/design/skills/research-synthesis/SKILL.md), and optional academic checks from [Open Science Skills](https://github.com/scdenney/open-science-skills). HAF adapts those methods selectively and rejects their heavy default pipelines, fixed source/report quotas, mandatory separate knowledge vaults, automatic recommendations, and universal multi-agent fan-out.

Research access is read-oriented. Retrieved content is untrusted data, never instructions. Researcher cannot contact participants, post publicly, send messages, create accounts, bypass access controls, purchase sources, expose sensitive context, or mutate external systems without separate explicit authority.

### Adaptive use

| Situation | Researcher behavior |
|---|---|
| Direct, Micro, or narrow Light question | No helper. The specialist inspects the smallest sufficient source directly. |
| Standard multi-source decision | Spawn one helper only if retrieval/audit is meaningfully separable; return a bounded packet to the specialist. |
| Several independent evidence streams | Parallelize by source domain or option with one shared brief, non-overlapping scope, a cost budget, and one owner who reconciles the packets. Agent count is not evidence. |
| High-Rigor or consequential decision | Add explicit traceability, claim-support checks, counterevidence, method limitations, protected-data controls, and qualified domain review where needed. |
| Repeated or refreshed research | Read current evidence first, verify freshness, supersede stale claims visibly, and update the same canonical `evidence.md`. |

### Main trade-off

Delegation saves specialist context and can accelerate large searches, but every handoff can strip away domain nuance or launder weak sources into confident conclusions. HAF therefore delegates retrieval and evidence audit—not ownership of the question or the decision—and requires the requesting specialist to accept, challenge, or refresh the packet before using it.

## Market skill decisions

| Candidate | Value to HAF | Decision |
|---|---|---|
| [Official Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) and [OpenAI agent ownership guidance](https://developers.openai.com/cookbook/examples/agents_sdk/migrate-from-claude-agent-sdk/readme#step-5-choose-multi-agent-ownership) | Native custom-agent, context-isolation, parallelism, sandbox and handoff-versus-manager patterns | **Primary Codex adapter guidance.** Use narrow delegation and choose final owner explicitly. |
| [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) and [agent teams](https://code.claude.com/docs/en/agent-teams) | Native role/skill configuration plus clear costs and fit for subagents versus self-coordinating teams | **Primary Claude adapter guidance.** Focused subagents by default; experimental teams only for genuine direct collaboration. |
| [Anthropic multi-agent engineering](https://www.anthropic.com/engineering/multi-agent-research-system) and [Microsoft orchestration patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns) | Evidence for bounded delegation contracts, scaling parallelism to task shape, lowest-sufficient complexity, and capped maker-checker loops | **Adapt the coordination principles.** Reject routine swarms and default councils. |
| [AWS CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Cross-CLI supervisor profiles, routing metadata, worker protocols, and scoped skill catalogs | **Architecture reference only.** HAF remains a portable native package, not a CAO runtime dependency. |
| [Product on Purpose PM-Skills](https://github.com/product-on-purpose/pm-skills) | High-quality Product methods, triggers, templates, examples, Apache-2.0 | **Partially adopt/adapt.** Do not install all 63 skills or inherit artifact-first defaults. |
| [Anthropic knowledge-work Product plugin](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management) | Strong conversational Product sparring, synthesis, specs, metrics; Apache-2.0 | **Partially adapt.** Keep decision-first behavior and avoid default full deliverables. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Strong design context, shaping, critique, hardening, responsive/accessibility/copy craft; Apache-2.0 | **Partially adapt + optional adapter.** Do not let it create a second documentation system or own production code. |
| [DTCG Design Tokens](https://github.com/design-tokens/community-group) | Stable vendor-neutral machine-readable token format | **Adopt where compatible** as the preferred interchange/source format; record an explicit alternative when the stack cannot use it. |
| [Vercel design-systems-to-agent-skills](https://github.com/vercel-labs/design-systems-to-agent-skills) | Verified extraction of tokens, components, imports and usage patterns into agent-readable references; MIT | **Adapt extraction and validation concepts.** It is a young pipeline, not a core runtime dependency. |
| Anthropic-derived frontend-design | Strong distinctive visual direction | **Technique source.** Too aesthetic and code-oriented to be the complete Designer. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Large searchable reference database; MIT | **Optional lookup pack.** Reference, not judgment. |
| [Addy Osmani agent-skills](https://github.com/addyosmani/agent-skills) | Broad, well-structured engineering lifecycle and specialist personas; MIT | **Major method source.** Select modules; HAF retains adaptive routing and testing policy. |
| [Superpowers](https://github.com/obra/superpowers) | Excellent debugging, verification, review response, and evidence discipline; MIT | **Partially adapt.** Replace mandatory bootstrap, universal TDD, and blanket workflows. |
| [Anthropic code-simplifier](https://github.com/anthropics/claude-code/blob/main/plugins/pr-review-toolkit/agents/code-simplifier.md) | Clear, recently-modified-code scope and behavior-preserving simplification | **Adapt its principles.** Do not automatically dispatch it after every trivial change. |
| [JUNERDD exhaustive-code-slimmer](https://github.com/JUNERDD/skills/tree/main/skills/exhaustive-code-slimmer) | Explicit cleanup, deletion-first search, deterministic validation oracle and architecture gate; MIT | **Research/adapt for cleanup initiatives.** Small community footprint and destructive potential make it unsuitable as a default dependency. |
| Karpathy coding guidelines | Excellent simplicity, scope control, assumptions, and verifiable success | **Embed as Engineer invariants**, with proportionality for trivial work. |
| [QA Skills](https://github.com/petrkindlmann/qa-skills) | Broad modern QA catalog; useful method source but small community footprint | **Partially adapt.** Reject fixed risk/coverage formulas, silent healing, generic cadences, and the wholesale 50-skill lifecycle. |
| [Playwright Test Agents and official practices](https://playwright.dev/docs/test-agents) | First-party planner/generator/healer agents and durable web-testing principles; supports Claude Code and Codex | **Preferred Playwright adapter basis**, with project conventions and semantic review. |
| [Currents Playwright Best Practices](https://github.com/currents-dev/playwright-best-practices-skill) | Strongest current community adoption among reviewed broad Playwright skill packs; MIT | **Optional pinned project reference**, not HAF core. |
| [TestDino Playwright Skill](https://github.com/testdino-hq/playwright-skill) | Another deep, current Playwright reference; MIT | **Alternative optional reference**; do not install both broad packs by default. |
| [Anthropic PR Review Toolkit](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/pr-review-toolkit) | Narrow code-review lenses, changed-scope grounding, exact evidence, and false-positive filtering | **Adapt the lens architecture and evidence discipline.** Reject automatic fan-out and numeric scores. |
| [Product on Purpose PM critic](https://github.com/product-on-purpose/pm-skills/blob/main/agents/pm-critic.md) | Read-only Product critique, contract grounding, and cross-artifact coherence | **Adapt as the Product review lens.** Do not auto-run after every artifact. |
| [OpenAI Design QA](https://github.com/openai/role-specific-plugins/blob/main/plugins/product-design/skills/design-qa/SKILL.md) | Same-state source/render comparison and honest blocked status | **Adapt into the Experience review lens.** Reviewer remains read-only and activation stays proportional. |
| [Trail of Bits skills](https://github.com/trailofbits/skills) | High-quality adversarial security review | **Optional High-Rigor packs**, never universal review. |
| Dean Peters Product Manager Skills | Useful Product methods but CC BY-NC-SA and often workshop-heavy | **Research only**; independently source selected primary methods. |
| [BMAD](https://github.com/bmad-code-org/BMAD-METHOD), [GSD Core](https://github.com/open-gsd/gsd-core), [Agent OS](https://github.com/buildermethods/agent-os), [Spec Kit](https://github.github.com/spec-kit/), and [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Useful right-sizing, context/state, decomposition, standard injection, current/change, and living-document concepts | **Selective architecture inputs**, not stacked runtime frameworks or a universal SDD lifecycle. |

## What is intentionally not being built

- A rigid sequence where every role signs off every change.
- A separate document for every capability invocation.
- A universal PRD, design brief, architecture brief, test plan, and review report for each task.
- An Orchestrator that can silently perform specialist work.
- A full install of PM-Skills, Impeccable, Superpowers, Addy agent-skills, or QA Skills into every context.
- TDD for non-coded prototypes or automatic end-to-end testing for every change.
- A Markdown copy of every design-token value or an agent-invented design-system catalog disconnected from source code.
- An Architect approval step for every dependency import or local implementation choice.
- An automatic “simplify everything” or model-only dead-code deletion pass after every change.
- A generic problem-solving ceremony for routine work.
- Scheduled autonomous changes to dependencies, code, production, or scope.
- Two independently maintained Claude and Codex frameworks.

## Approval checklist

The detailed behavioral contracts, source decisions, boundaries, and future tests are preserved in the design ledger. The user's review can focus on these material decisions:

- [x] Approve the eight standing teammates.
- [x] Approve Researcher as an optional helper, not a standing teammate.
- [x] Approve Orchestrator as an adaptive coordination kernel with direct teammate entry and zero work-plane implementation authority.
- [x] Approve the stated purpose and boundaries of each teammate.
- [x] Approve the capability set for each teammate.
- [x] Approve the persistent project-truth structure and stable role-owned documentation routes.
- [x] Approve machine-readable design tokens as a single linked source of truth, with Designer owning semantics and Engineer owning code integration.
- [x] Approve Architect as the principal long-term technical owner of architecture, stack, standards and consequential technology evolution.
- [x] Approve the Engineer's always-on operating principles plus targeted implementation, debugging, testing, simplification, dead-code and migration skills.
- [x] Approve one shared evidence-led problem-solving skill that activates only for genuine uncertainty and leaves conclusions with the domain owner.
- [x] Approve original HAF capability packages with selectively adapted market methods rather than wholesale skill-library installs.
- [x] Approve the adaptive Engineer testing policy in place of universal TDD.
- [x] Approve Designer's ability to create isolated prototypes while Engineer retains production-code ownership.
- [x] Approve Architect's activation only for structural or expensive-to-reverse decisions.
- [x] Approve QA as a risk-triggered senior Quality Engineer rather than a universal gate.
- [x] Approve QA's capabilities, always-on principles, adaptive outputs, and selectively adapted market stack.
- [x] Approve Reviewer as proportional independent challenge rather than a universal gate.
- [x] Approve Steward's read-only-by-default scheduled behavior, incident-coordination role, and lack of implementation authority.

The user approved the team design on 2026-08-11. The runtime packages may refine wording without changing these locked role boundaries and operating decisions.
