# Frontend development plugin: interface decisions, precedent, language and journey evidence

The `frontend-development` plugin carries generic methods for deciding what a user interface should be and for checking that the built journey works. Use it when the question is what users see, read or do, or whether they can complete a journey. It does not own product direction, framework implementation, backend authority or design-tool installation. For a distinctive visual direction or an expressive web experience, read [creative interface work](creative-interface.md).

## Skills

Research informs the design decision, copy expresses it, usability evidence judges it and journey testing verifies it. None of them becomes the decision.

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [interface-design](skills/interface-design/SKILL.md) | method | Navigation, hierarchy, interaction, accessibility behavior, design review, handoff and clickable prototypes from specifications | An accepted or delegated direction plus rendered checks |
| [ux-research](skills/ux-research/SKILL.md) | method | Precedent: comparable products, observation versus inference | Choosing the direction or copying a shipped design |
| [ux-writing](skills/ux-writing/SKILL.md) | method | Labels, instructions, errors, empty states and confirmations in context | Changing behavior or product commitments |
| [usability-research](skills/usability-research/SKILL.md) | method | Study design and synthesis of supplied sessions | Inventing participants or generalizing past the sample |
| [testing-journey](skills/testing-journey/SKILL.md) | method | Journey claims, evidence choice, automation and diagnosis | Unit coverage, load testing or release approval |
| [impeccable](skills/impeccable/SKILL.md) | method (acquired) | Its own design, critique, polish and animation workflow | Becoming the project's design authority |
| [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) | method (acquired) | Searchable style, palette, type and UX-rule candidates | Research evidence or accessibility proof |

## Optional expertise and fallback

This package stops at a handoff and rendered acceptance evidence. A stack package, when installed, owns framework, styling and native-platform mechanics; without one, the agent follows the project's code and the framework's primary documentation. Interface states express backend authority and tenant isolation; they do not reimplement them. When the acquired systems disagree, the local decision weighs product direction, the design system, accessibility and observed evidence.

## Boundaries

A screenshot does not prove keyboard behavior, persistence or participant success. A heuristic review is not a usability study. A design request does not reopen accepted branding or scope.

## Authority and optional tools

[mcp.json](mcp.json) declares optional endpoints for Figma, Mobbin and Refero. Declared is not connected: the client must add and authenticate each one, and Mobbin and Refero need a paid plan. The methods work without them. Publishing a design, recruiting a participant or changing a production surface needs scope from the request.

## Upstream sources

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `c3bb418` | Apache-2.0 |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `b7d5353` | MIT |

Each keeps its `UPSTREAM-LICENSE.txt`; `impeccable` also has an `UPSTREAM-NOTICE.md`.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit the local `skills/*/SKILL.md` files, their references and `creative-interface.md`. Update acquired folders only through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots).
