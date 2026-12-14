# Development tooling plugin: command, pipeline and dependency craft for selected tools

The `development-tooling` plugin carries the engineering craft around a project's toolchain: Bash and CLI design, provider-neutral CI/CD design, performance checks, conventions for selected tools and two focused security reviews. Use it when the work is a script, a command surface, a pipeline, a load test or a dependency audit. It does not choose the toolchain or make the release decision.

## Skills

All eight skills are methods. Design skills say what a pipeline or command promises; implementation skills express that in a chosen tool; review skills look for risk the author missed.

| Skill | Owns | Stops at |
| --- | --- | --- |
| [bash-engineering](skills/bash-engineering/SKILL.md) | Shell interfaces, exit codes, failure propagation, cleanup | State or data modeling that needs a structured language |
| [cli-development](skills/cli-development/SKILL.md) | Command grammar, input precedence, output, help, compatibility | Parser library choice |
| [ci-cd-pipelines](skills/ci-cd-pipelines/SKILL.md) | Stages, artifact promotion, gates, release flow, recovery | Vendor syntax or the release decision |
| [performance-testing](skills/performance-testing/SKILL.md) | Load claims, workload model, k6 scenarios, interpretation | Capacity purchase or production load without authority |
| [tooling-conventions](skills/tooling-conventions/SKILL.md) | Selected CI, container, quality, telemetry and browser tools | Tool selection |
| [github-actions-hardening](skills/github-actions-hardening/SKILL.md) (acquired) | Actions threat model: injection, triggers, token scope, secrets | Application security or pipeline redesign |
| [playwright-cli](skills/playwright-cli/SKILL.md) (acquired) | Browser automation and inspection through `playwright-cli` | Test strategy or real-device coverage |
| [supply-chain-risk-auditor](skills/supply-chain-risk-auditor/SKILL.md) (acquired) | Advisories, lockfile risk, abandoned upstreams, install scripts | License review or automatic upgrades |

## Boundaries

- Project conventions select the CI host, container runtime, load tool and browser driver. `tooling-conventions` and `performance-testing` apply only after that choice.
- Authored, linted, built, released, deployed and outcome-verified are distinct states. A green job or a passing load test is not a release.
- The acquired skills keep their upstream bodies and controls. Their presence does not adopt a provider.

## Authority and optional tools

The package declares no MCP servers. It does not install Bash, Docker, k6, Playwright, GitHub CLI or any scanner. Running a workflow, building an image, publishing an artifact or loading a non-production target needs scope from the request and access to that system. The supply-chain auditor writes a report; it does not change dependencies.

## Upstream sources

| Skill | Source | Pin | License |
| --- | --- | --- | --- |
| `playwright-cli` | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | `b85c7a7` | Apache-2.0 |
| `github-actions-hardening` | [github/awesome-copilot](https://github.com/github/awesome-copilot) | `143a3d9` | MIT |
| `supply-chain-risk-auditor` | [trailofbits/skills](https://github.com/trailofbits/skills) | `82fe822` | CC-BY-SA-4.0 |

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit the local `skills/*/SKILL.md` files and their references. Update acquired folders only through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots).
