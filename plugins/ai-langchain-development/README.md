# AI LangChain development plugin: LangChain and LangGraph implementation

The `ai-langchain-development` plugin carries implementation guidance for LangChain agents and LangGraph workflows: dependencies, graph construction, state and persistence. It is stack-specific and applies only after the project has chosen these libraries.

Use this package when the work is to build with LangChain or LangGraph rather than to decide what the AI feature should do. It covers package and dependency choices, `create_agent` tools and middleware, `StateGraph` nodes and edges, commands and streaming, and checkpoint or conversation persistence.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [langchain-dependencies](skills/langchain-dependencies/SKILL.md) | method (acquired) | Package versions, installation and dependency management for LangChain projects | A compatible, installed set of packages |
| [langchain-fundamentals](skills/langchain-fundamentals/SKILL.md) | method (acquired) | Agents with `create_agent`, tool definitions, middleware, human-in-the-loop and error handling | A working agent; evaluation is separate |
| [langgraph-fundamentals](skills/langgraph-fundamentals/SKILL.md) | method (acquired) | StateGraph, state schemas, nodes, edges, Command, Send, invoke and streaming | A working graph |
| [langgraph-persistence](skills/langgraph-persistence/SKILL.md) | method (acquired) | Checkpointing, conversation memory, history and subgraph persistence | State that persists and resumes as intended |

## Optional expertise and fallback

What the feature should do, which model it uses and how it is evaluated come from AI design and evaluation expertise when installed. Without it, the agent uses the accepted design, the project's code and the LangChain documentation for the installed release, and keeps the same acceptance.

## Boundaries

- Evaluation design and evidence belong to the AI evaluation activity and the Python evaluation package.
- Provider and model selection, product behavior and acceptance remain with their owning activities.
- Deployment, credentials and runtime operations belong to delivery and platform packages.

## Upstream sources

Each packaged skill keeps its upstream license file; `UPSTREAM-NOTICES.json` in the built package records adaptations.

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| langchain-dependencies, langchain-fundamentals, langgraph-fundamentals, langgraph-persistence | langchain-ai-langchain-skills | `16a992f` | MIT |

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Acquired skills stay pinned in `agent-depot.json`; update them through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots) and never edit the upstream body.
