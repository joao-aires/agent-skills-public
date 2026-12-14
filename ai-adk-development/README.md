# AI ADK development plugin: Google ADK architecture, implementation and maintenance

The `ai-adk-development` plugin packages the complete Google ADK skill suite for a project that has already chosen ADK. Use it when a decision depends on how ADK executes: nodes and graphs, `Context` and event flow, checkpoints and resumption, agents with tools and sub-agents, or a run that misbehaves. It does not choose the model provider, design product behavior or decide whether an evaluation is sufficient.

## Skills

All eleven skills are acquired methods.

| Skill | Owns |
| --- | --- |
| [adk-architecture](skills/adk-architecture/SKILL.md) | Runtime model: node and graph execution, context and events, checkpoints, state boundaries |
| [adk-agent-builder](skills/adk-agent-builder/SKILL.md) | Python agents with tools, graph workflows, composition and handoff |
| [adk-debug](skills/adk-debug/SKILL.md) | Sessions, events, tool calls and model requests with `adk run` and `adk web` |
| [adk-review](skills/adk-review/SKILL.md) | Review of an uncommitted ADK changeset |
| [adk-style](skills/adk-style/SKILL.md) | Python and repository conventions |
| [adk-unit-design](skills/adk-unit-design/SKILL.md) | As-built architecture document for one code unit |
| [adk-unit-guide](skills/adk-unit-guide/SKILL.md) | Hands-on developer guide for one code unit |
| [adk-sample-creator](skills/adk-sample-creator/SKILL.md) | New samples under `contributing/samples/` |
| [adk-verify-snippets](skills/adk-verify-snippets/SKILL.md) | Run every Python block in a Markdown file and report results |
| [adk-git](skills/adk-git/SKILL.md) | Commit messages and pull-request descriptions for the ADK repository |
| [adk-setup](skills/adk-setup/SKILL.md) | Local environment: uv, extras, pre-commit and a first test run |

## Boundaries

- Model and provider choice, prompt strategy and evaluation policy belong to AI design and evaluation guidance.
- Requirements, architecture and contracts are accepted before this package applies.
- Delivery, credentials and scale-out belong to delivery and platform work.
- The skills cross-reference each other, so the whole upstream group is packaged at one pin.

## Upstream source

The suite comes from `google-adk-python` at `6be386d` under Apache-2.0. Each skill keeps its upstream license file.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Acquired skills stay pinned in `agent-depot.json`; update them through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots) and never edit the upstream body.
