---
name: interface-design
description: >-
  Method for interface design: complete user interfaces across navigation, visual hierarchy,
  behavior, shared composition and accessibility, within accepted product direction. Applies
  when new UI is designed, a change crosses screens, a visual refinement or design review is
  asked for, or a design is handed to implementation.
user-invocable: true
metadata:
  kind: method
  domain: frontend
  phase: design
  scope: generic
  invocation: both
---

# Design and refine the complete interface experience

Own a coherent user-facing experience rather than separate visual, interaction and critique phases. Work from actual user tasks, accepted product decisions, existing application evidence and the requested stopping point. The method applies across web, desktop, browser extensions and native applications; domain specialists contribute application constraints and archetype patterns, and the accepted technical stack owns implementation.

The package ships several optional design methods. Choose the one that fits the decision; no single method is a mandatory baseline. [UI/UX Pro Max](../ui-ux-pro-max/SKILL.md) is a searchable candidate catalogue for styles, palettes, typography and UX rules; use it when those choices are open and its candidates fit the brief. [Impeccable](../impeccable/SKILL.md) is a rendered critique, refinement and build system with its own workflow; use it when that workflow fits the requested surface. [UX research](../ux-research/SKILL.md) supplies precedent and evidence. When methods disagree, treat their output as advice, choose a primary method, and reconcile against the accepted product direction, design system, accessibility requirements and observed evidence. Do not run competing systems side by side without a clear synthesis.

For consequential UI work, run UX research before settling the direction, then produce at least three materially different directions at comparable fidelity. Show the directions to the user and ask for focused feedback; when work is unattended or the user delegates, record the chosen direction and assumptions instead. Record what feedback changed and which direction was chosen before implementation. State what each direction optimizes and sacrifices, including empty, loading, error, denied and recovery states. Three cosmetic variants of one direction are not an option set. A routine local change still needs one recommended direction with a short rationale.

Use this skill to support design, implementation, improvement and review activities. Direct requests to design, inspect or critique do not authorize source edits; authorized implementation preserves behavior and existing design commitments. A visual-only improvement should not redesign navigation, and a changed flow should not unnecessarily reopen branding.

## Choose the needed depth

| Requested work | Primary focus |
| --- | --- |
| New product or substantial redesign | User tasks, flows, foundation choices, contextual visual direction and a representative rendered slice |
| Navigation, forms or dialog changes | Destinations, state transitions, focus, error/recovery, drafts and affected callers |
| Visual refinement | Real hierarchy, spacing, typography, color, density, borders, depth, images and accepted tokens |
| Read-only critique | Observed defects, severity, specific surface/state, smallest justified correction and verification gaps |
| Design handoff and implementation | Shared composition, component/state mapping, responsive variants and actual rendered/behavioral checks |

Establish audience, task, content, platform, roles, accepted choices and scope. Before settling a new design, inspect existing project constraints, the connections under [Composition](#composition) for relevant **application-archetype/domain** expertise (tasks, objects, data semantics and candidate patterns), **platform/technical** expertise (native surface, actual component-system behavior, accessibility contracts and feasibility), and accepted product evidence. Those inputs shape the design; they are not downstream implementation details. Select optional specialists by capability and installed descriptions, not a hardcoded catalogue or dependency. Distinguish evidence, hypotheses and reversible proposals. Ask only for material unresolved decisions; do not require a brand-asset hunt or research study for routine UI work.

## Discover direction and select supporting methods

When a consequential design choice is open, read [Design Discovery](references/design-discovery.md) and run [UX research](../ux-research/SKILL.md) to assemble precedent. Show at least three materially different directions using the same representative task and realistic content. Use wireframes for a structural choice and rendered mockups for a visual choice. Explain the tradeoff, recommend a direction and ask for the user's decision in plain language. If the user delegates, state the choice and its assumptions. Keep unanswered decisions visible.

When the direction is settled, reuse it. For a routine repair, go directly to the affected behavior and its verification.

This package ships three supporting methods. [UI/UX Pro Max](../ui-ux-pro-max/SKILL.md) offers searchable candidate styles, palettes, typography and UX rules; [UX research](../ux-research/SKILL.md) supplies precedent and a comparable direction set when a consequential choice is open; [Impeccable](../impeccable/SKILL.md) supplies rendered critique, refinement and build workflows. Read [bundled design methods](references/bundled-design-methods.md) when selecting them. Load the methods the task needs, choose a primary method for the decision, preserve native invocation controls and direct invocation, and reconcile advice against the shared brief. This is agent selection and file loading, not a runtime dependency resolver or guaranteed automatic activation. Optional expertise outside this package remains capability-discovered.

For an expressive web experience, interactive canvas or motion editor, read [creative implementation](references/creative-implementation.md) and its original worked mechanisms. For a multi-screen clickable prototype built from journeys and screen specifications, read [specified prototypes](references/specified-prototypes.md), and [prototype foundations](references/prototype-foundations.md) for the shared system it is built on. For browser implementation or visual regression, read [rendered QA](references/rendered-qa.md); capture, inspect, repair and recheck actual output rather than treating screenshots as an unchecked deliverable.

## Decide structure, behavior and appearance in one loop

1. **Organize the work.** Map recurring tasks, objects, entry points, navigation, current context and return paths before inventing screens. Separate operation controls from durable settings. Choose pages, panels or dialogs for task complexity and continuity, not habit. For substantial changes read [navigation and configuration](references/navigation-and-configuration.md).
2. **Specify interaction contracts.** Trace the meaningful journey through success, failure, cancellation and recovery. Resolve URL, local draft, server and background state ownership; loading/empty/error/denied/stale states, repeated actions, pending results, lost edits and focus restoration. Consider keyboard, screen reader, touch and applicable native lifecycle. Read [interaction references](references/interaction-references.md) for unfamiliar interaction patterns.
3. **Preserve compatible foundations.** Use the established design system, component anatomy, semantic tokens, shared page shell and appearance policy. For a new interface, choose a component system and supported light/dark behavior before dependent mockups. Read [UI foundations](references/ui-foundations.md) when those choices are genuinely open.
4. **Give content a visual hierarchy.** Choose composition, typography, reading measure, density, spacing, color, depth, iconography and imagery based on the task. Make primary information/action prominent without making every card, button or label compete. Read [visual principles](references/visual-principles.md) for practical decisions, [visual craft](references/visual-craft.md) when creative direction is genuinely open, and [visual direction](references/visual-direction.md) for substantial explorations or design handoffs.
5. **Unify related views.** Establish consistent application identity, navigation, title/context, local actions, content frame and component roles. Preserve justified variants such as dense operational tables, focused editors and native surfaces without making every page look identical.

**Compose with specialists without surrendering design judgment.** Domain/archetype guidance may determine which objects, metrics, workflows and interaction structures are essential; platform guidance may constrain surface lifecycle, component anatomy and achievable behavior. Combine those inputs with generic hierarchy, IA and interaction principles into one proposal. When advice conflicts, prioritize accepted product/user goals, actual domain/authority invariants, accessibility/platform contracts and observed evidence; compare alternatives rather than assuming that a particular library or upstream aesthetic style wins. Specialists retain their independent decision methods and can propose the design directly; this skill should not redo their work or require its own invocation to make them useful. Technical feedback and tested outcomes can reopen design decisions. Future archetypes integrate through specialist descriptions and conditional references, with no change to this skill's route list.

## Carry the design decision into implementation

Keep one handoff in the existing brief, task or design record. Capture the chosen direction and whether it was accepted or delegated, what feedback changed, and what the first render should demonstrate. Include the affected flows, states, shared patterns and checks needed to implement it. Reuse an adequate handoff and record any unresolved choice that affects the build.

When implementation is authorized, build a representative slice from that handoff. Inspect the first render against the agreed task and checks, then revise discrepancies before propagating the design. Carry any new feedback or revised decision into the same record. A small edit needs only the relevant decision and check.

Apply the relevant subset of these decisions to a scoped request; do not impose a lengthy process on a small fix. `ux-writing` owns specialist message/copy work, and `usability-research` owns participant-study planning and analysis. Domain-specific data/tenant contracts and platform-specific implementation mechanics remain with their relevant specialists; their consequences for hierarchy, actions and behavior must inform the design before implementation.

## Inspect a representative slice, then propagate

Use text, wireframes or wireflows to settle structural uncertainty, and actual renders/prototypes to assess appearance. Choose an artifact that answers the question rather than mandating Figma, Storybook or a particular tool. Inspect realistic content and meaningful states, including long labels, an error/recovery path, relevant viewport widths and supported appearance modes.

For refinement or review, identify the precise surface and state, observation, user impact, probable shared cause and correction. Prioritize task blockers, accessibility and misleading outcomes before comprehension, efficiency and polish. Read [visual review](references/visual-review.md) for diagnosis and [component/token audits](references/component-and-token-audits.md) when reuse or cross-page drift is the problem. Fix shared definitions before copying page-specific overrides: a change to how something looks or behaves belongs in the shared tokens, components or fixtures first, and pages then adopt it and drop the local version. Then reconcile affected callers, dialogs, portals, routes, role variants and narrow layouts. Report unverified coverage.

Keep measured accessibility claims distinct from aesthetic judgments. When proposing numeric contrast or component-identification fixes, read [measurement and applicability](references/measurement-and-applicability.md) and check the actual rendered and proposed values against applicable requirements. A screenshot is not evidence of keyboard behavior, persistence or participant success.

## Verify the requested outcome

Compare related rendered surfaces, inspect content growth and meaningful platform/locale/theme variants, and exercise the affected primary journey and critical failure path when runtime access permits. Component stories demonstrate component states; real route/API/persistence checks are separate evidence. A design-only request stops at a clear direction and acceptance evidence plan; a review-only request leaves sources unchanged. Return decisions, affected surfaces and states, mappings to shared patterns, observed checks and precise gaps.

## Provenance and limits

[Refactoring UI](https://refactoringui.com/) by Adam Wathan and Steve Schoger informs the original contextual heuristics in [visual principles](references/visual-principles.md) and [visual review](references/visual-review.md). The [creative visual-craft reference](references/visual-craft.md) also draws original lessons from the [Anthropic frontend-design skill](https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/frontend-design), without reproducing its instructional text. These are judgment aids, not universal style rules. Do not reproduce or distribute copyrighted book passages, images, templates, palettes or assets.

## Composition

- **Stack.** For the native surface, actual component-system behavior, accessibility contracts and implementation feasibility, use installed stack expertise when it is available.
- **Discipline.** For application-archetype and domain tasks, objects, data semantics and candidate patterns, use installed domain expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
