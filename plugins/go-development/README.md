# Go development plugin: accepted services, libraries and CLIs

The `go-development` plugin carries implementation guidance for Go: modules and package boundaries, lifecycle and error contracts, concurrency, dependency choice and verification. It is stack-specific and applies to an accepted design.

Use this package when the work depends on Go mechanics: how to shape packages and APIs, how errors and lifecycle are expressed, how concurrency and cancellation are bounded, or which standard tooling proves the change.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [go-conventions](skills/go-conventions/SKILL.md) | method | Module and package structure, API and error contracts, lifecycle, concurrency, dependencies and checks | A verified change within the accepted contract |

## Optional expertise and fallback

Service design, data and delivery practice come from those capabilities when installed. Without them, the agent uses the accepted design, the project's code and the Go documentation, and keeps the same acceptance.

## Boundaries

- Service behavior, authority and data contracts belong to backend design.
- Infrastructure, pipelines and release stay with delivery and platform packages.
- The package does not select Go for a project; the accepted stack does.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Edit the owning `SKILL.md` and its references; the [maintainer reference](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md) covers checks and builds.
