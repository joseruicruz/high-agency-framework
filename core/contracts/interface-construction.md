# Interface Construction Contract

Use this contract whenever work creates or materially changes a user interface. It turns accepted Product and Experience truth into coherent implementation without making any framework, component library, registry, design tool, or MCP server mandatory.

## Start from native project truth

Before creating interface code:

1. Confirm the user task, accepted behavior, relevant states, and current visual direction.
2. Read the project's design context, design system, semantic tokens, engineering conventions, component catalog, and nearby implemented journeys when they exist.
3. Treat executable tokens, components, tests, stories, and product code as native sources. Link them from project truth rather than copying them into prose.
4. If the project has no accepted system, establish only the smallest reference experience and foundation needed for the current journey. Do not build a speculative universal design system.

## Reuse and sourcing ladder

Use the first sound source that satisfies the accepted experience:

1. existing feature or page patterns;
2. existing domain or product components;
3. existing shared interface components;
4. semantic tokens or supported variants for a visual change;
5. the project's approved platform or accessible primitive for a behavioral change;
6. an approved registry or component source, after inspecting its code, dependencies, compatibility, and license;
7. a custom implementation only when the preceding sources cannot satisfy the need cleanly.

Reuse is not permission to preserve a poor fit. Extend an established component when the concept and contract remain the same. Create a distinct component when behavior, semantics, or usage has become meaningfully different; do not overload a simple component until it becomes ambiguous.

For simple controls, prefer native platform behavior. For composite interactions such as dialogs, menus, listboxes, comboboxes, tooltips, tabs, and popovers, prefer an approved accessible primitive over manually recreating keyboard navigation, focus management, dismissal, positioning, selection state, or assistive-technology semantics. Manual behavior requires a demonstrated gap and proportionate regression evidence.

## Ownership and promotion

- Keep domain-specific components close to the product area or feature that owns their meaning.
- Keep shared interface components focused on stable cross-product semantics, states, and variants.
- Promote a candidate into the shared system only after a second real use, a committed near-term consumer, or a required shared constraint justifies it.
- Change semantic tokens when the meaning should change system-wide. Add a local variant or component when the difference is intentionally contextual.
- Designer owns experience semantics, interaction intent, states, and token meaning. Engineer owns production implementation, dependencies, integration, and executable verification.

## External sources and tools

Registries, design tools, documentation services, skills, and MCP servers are optional discovery or delivery mechanisms. They do not replace repository truth or grant authority to install unreviewed code. Prefer project-scoped configuration when a tool is useful only to one project, keep credentials out of committed files, and preview or diff generated changes when the source supports it.

HAF core remains stack-neutral. Record an accepted stack, component source, primitive library, registry, and tool integration in the owning project's architecture, design-system, or engineering truth only when that choice is real.

## Verification and reconciliation

Verify the states and risks the interface actually contains. Relevant evidence may include:

- the primary journey plus loading, empty, error, disabled, destructive, and recovery states;
- keyboard order, focus entry/return, dismissal, accessible names, roles, and announcements;
- responsive behavior, content expansion, touch targets, contrast, and reduced motion;
- visual or interaction regression checks at the cheapest useful fidelity;
- dependency, bundle, or performance impact when the change makes it material.

After implementation, update project design-system, token, engineering, or quality truth only when accepted behavior, a native source, an approved dependency, or a reusable rule changed. A one-off component does not need a new process artifact.
