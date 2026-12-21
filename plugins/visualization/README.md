# Visualization plugin: portable diagrams, decks and explorable system views

The `visualization` plugin turns an explanation into a self-contained artifact: a static architecture diagram, a single-file presentation or an explorable system-flow model. Use it when an explanation must be delivered as a portable visual rather than prose. It owns the artifact's narrative, rendering and inspection, not the truth of the architecture it depicts. These are explanatory artifacts, not product UI.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [architecture-diagramming](skills/architecture-diagramming/SKILL.md) | activity | View selection, element and relationship meaning, notation, responsive HTML and render inspection | A delivered diagram with evidence scope, assumptions and checks |
| [presentation-building](skills/presentation-building/SKILL.md) | activity | Audience and message, argument structure, slide contribution, visual direction and slide inspection | A delivered deck with actual checks and remaining gaps |
| [system-flow-explorer](skills/system-flow-explorer/SKILL.md) | workflow | Scenario model, actors, messages, C4 depth, JSON schema, rendering and structural validation | A validated model and rendered explorer with cited evidence |

You start each of these by name, such as `/visualization:presentation-building` in Claude Code. The agent does not pick them on its own (`disable-model-invocation: true`), so describing the deck or diagram you want is not enough on clients that honor that setting.

Each skill decides meaning before layout and rendering, and inspects the delivered artifact rather than trusting the source or a successful write.

## Optional expertise and fallback

Evidence about the current system comes from current-system mapping and the project's records. Proposed architecture and its acceptance come from design work. When those are absent, the skill works from the evidence supplied and labels each part as proposed, implemented or unknown. A diagram can illustrate a proposal; it cannot accept one. The project's artifact home map decides where an artifact lives.

## Boundaries

Structural validation, a rendered screenshot or a successful script run proves the artifact, not that its architectural claims are correct. Hosting, sharing or publishing needs scope from the request; the skills install and deploy nothing.

## Authority and optional tools

The package declares no MCP servers. Diagrams and decks need no server or runtime. The explorer validates and renders with the Python 3.10+ standard library. Optional browser checks use an existing Playwright installation and are reported as skipped when it is unavailable. Do not install browser dependencies only to render.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md`, their references, the presentation skeleton and the explorer's assets and scripts. Render and inspect changed diagrams and decks.
