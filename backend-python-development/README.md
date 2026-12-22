# Backend Python development plugin: FastAPI, persistence and Python automation

The `backend-python-development` plugin carries implementation guidance for Python services and operational tooling: FastAPI and SQLAlchemy structure, Alembic migrations, modern project tooling and automation design. It is stack-specific and applies to an accepted backend design.

Use this package when the decision depends on Python mechanics: how to shape a FastAPI service and its persistence layer, how to evolve a schema safely, how to configure a modern Python project, or how to build a maintainable operational automation with a real CLI.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [backend-conventions](skills/backend-conventions/SKILL.md) | method | FastAPI/SQLAlchemy structure, API contracts, auth, sessions, jobs and Alembic migrations | A verified service change within the accepted design |
| [modern-python](skills/modern-python/SKILL.md) | method (acquired) | Project tooling with uv, ruff and ty; new projects, scripts and migrations | A configured project |
| [python-automation-engineering](skills/python-automation-engineering/SKILL.md) | method | Operational automation and reporting tools with ergonomic CLIs, typing and tests | A tool with a verified, reported outcome |

## Optional expertise and fallback

Service behavior, API contracts and schema design come from backend and database expertise when installed. Without it, the agent uses the accepted design, the project's code and the libraries' documentation, and keeps the same acceptance.

## Boundaries

- Service behavior, authority, transactions and failure contracts belong to backend design; this package implements them.
- Infrastructure, pipelines and release authorization belong to delivery and platform packages.
- Generic language selection and framework comparison remain with the design activity.

## Upstream sources

Each packaged skill keeps its upstream license file; `UPSTREAM-NOTICES.json` in the built package records adaptations.

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| modern-python | trailofbits-skills | `82fe822` | CC-BY-SA-4.0 |

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Acquired skills stay pinned in `agent-depot.json`; update them through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots) and never edit the upstream body.
