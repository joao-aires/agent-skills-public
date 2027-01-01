# Frontend React development plugin: React, Next.js, shadcn and Tailwind

The `frontend-reactjs-development` plugin carries implementation guidance for React and Next.js interfaces, with shadcn components, Tailwind design systems and performance patterns. It is stack-specific and composes with generic interface design.

Use this package when an accepted interface design needs React implementation: component structure and composition, the selected styling and component system, accessible primitives, data fetching and rendering boundaries, and performance work that survives review.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [frontend-conventions](skills/frontend-conventions/SKILL.md) | method | React/Next.js structure with the selected component system, styling conventions and implementation checks | The accepted interface, implemented and checked |
| [shadcn](skills/shadcn/SKILL.md) | method (acquired) | Component installation, composition, styling and debugging in shadcn projects | Components added and working |
| [tailwind-design-system](skills/tailwind-design-system/SKILL.md) | method (acquired) | Design tokens, component libraries and responsive patterns with Tailwind v4 | Tokens and patterns in place |
| [vercel-composition-patterns](skills/vercel-composition-patterns/SKILL.md) | method (acquired) | Component composition patterns that replace boolean-prop proliferation | A component API that composes |
| [vercel-react-best-practices](skills/vercel-react-best-practices/SKILL.md) | method (acquired) | React and Next.js performance guidance for writing and reviewing code | Findings or fixes with their performance reason |

## Optional expertise and fallback

Navigation, interaction and visual direction come from interface design expertise when installed. Without it, the agent uses the accepted design, the project's existing components and the libraries' documentation, and keeps the same acceptance.

## Boundaries

- Information architecture, interaction and visual direction belong to interface design; this package implements them.
- Backend contracts, data authority and deployment stay with their owning activities.
- A component library preference does not select the stack; the project does.

## Upstream sources

Each packaged skill keeps its upstream license: a license file, or the frontmatter license for the Vercel skills. `UPSTREAM-NOTICES.json` in the built package records adaptations.

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| shadcn | shadcn-ui-ui | `6b600cf` | MIT |
| tailwind-design-system | wshobson-agents | `46891e7` | MIT |
| vercel-composition-patterns, vercel-react-best-practices | vercel-labs-agent-skills | `063bee9` | MIT |

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Acquired skills stay pinned in `agent-depot.json`; update them through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots) and never edit the upstream body.
