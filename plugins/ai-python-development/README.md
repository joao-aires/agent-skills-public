# AI Python development plugin: providers, MCP servers, evaluation suites and observability

The `ai-python-development` plugin carries the Python side of AI implementation: model and provider adapters, standalone MCP servers, DeepEval suites and OpenTelemetry instrumentation. It is stack-specific and composes with the generic AI design and evaluation activities.

Use this package when an accepted AI design needs Python implementation detail: a version-matched provider adapter, a FastMCP interface, an evaluation suite that runs, or traces and spans that explain an AI task. It does not decide what to evaluate or whether a result is good enough.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [ai-conventions](skills/ai-conventions/SKILL.md) | method | Python model/provider adapters and standalone FastMCP interfaces, version-matched SDK use and packaging | The accepted provider boundary or MCP interface, implemented |
| [ai-deepeval-testing](skills/ai-deepeval-testing/SKILL.md) | method | DeepEval suites for model, retrieval, agent trajectory, conversation and end-to-end quality | Actual results and their limits, not the delivery decision |
| [mcp-builder](skills/mcp-builder/SKILL.md) | method (acquired) | Model Context Protocol server design and implementation | A tested server |
| [python-ai-observability](skills/python-ai-observability/SKILL.md) | method | OpenTelemetry setup and verification for AI tasks, tools and retrieval | Verified telemetry, not quality scoring or backend deployment |

## Optional expertise and fallback

Evaluation criteria, cases and graders come from AI evaluation expertise when installed, and service design from backend expertise. Without them, the agent uses the accepted design, the project's code and the vendor's documentation for the installed release, and keeps the same acceptance.

## Boundaries

- Evaluation cases, graders and sufficiency belong to AI evaluation expertise; this package implements the chosen approach.
- Product behavior, provider strategy and model choice are accepted elsewhere.
- Serving, scaling and release belong to delivery and platform packages.

## Upstream sources

Each packaged skill keeps its upstream license file; `UPSTREAM-NOTICES.json` in the built package records adaptations.

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| mcp-builder | anthropics-skills | `8a1541c` | Apache-2.0 |

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Acquired skills stay pinned in `agent-depot.json`; update them through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots) and never edit the upstream body.
