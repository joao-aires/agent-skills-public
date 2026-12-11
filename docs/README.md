# Conditor documentation

Conditor is a product-development methodology for coding agents. These pages are grouped by what you need to do. Each concept has one owner page; other pages link to it. Contracts, catalogs and examples live in the owning skill and are linked, not copied.

## Understand

| Need | Read |
| --- | --- |
| Decide whether Conditor fits and what to install | [Root README](../README.md) |
| Learn the model: activities, artifacts, evidence, kinds, connections and authority | [Concepts](concepts.md) |
| See why the model has its current shape | [Decision 0001](decisions/0001-conditor-restructure.md) |

## Use

| Need | Read |
| --- | --- |
| Build, load, update, uninstall or verify the bundles in a client | [Installation](installation.md) |
| Choose an activity, a path or a request pattern | [Usage](usage.md) |
| See where each activity fits in the lifecycle, and the starting situations | [SDLC coverage](concepts.md) |
| Record a change, choose an artifact home or hand off work | [Engineering artifacts and workspaces](artifact-workflow.md) |
| Plan and evaluate a distinctive interface | [Creative interface work](creative-interface.md) |
| See a realistic request become an artifact | [Worked examples](../examples/README.md) |
| Look up skills by area, applicability or origin | [SDLC skill reference](sdlc-reference.md) |
| Browse the generated skill inventory | [Skills map](skills-map.md) or the [filterable explorer](skills-map.html) |
| Explore the declared relationships | [Skill graph](visualizations/skill-graph.html) · [relationship board](visualizations/sdlc-relationships.html) · [model JSON](visualizations/skill-graph.json) |
| Replace an old installation, package or skill name | [Migration](migration.md) |

## Run in a software factory

| Need | Read |
| --- | --- |
| Run Conditor with queued agent work: ownership, ports, host requirements and limits | [Factory use](concepts.md#how-does-conditor-fit-a-software-factory) |

## Extend

| Need | Read |
| --- | --- |
| Change, validate or review the collection | [Maintainer guide](maintainer-reference.md) |
| Look up allowed metadata values and validation rules | [Metadata reference](metadata.md) |
| Write or review a plugin README | [Plugin README template](maintainers/plugin-readme-template.md) |
| Add a language, framework or platform | [Adding stack support](maintainers/adding-stack-support.md) |
| Acquire or update committed upstream snapshots | [Upstream maintenance](maintainers/upstreams.md) |
| Check sources, licenses, adaptations and plugin ownership | [Source catalogue](maintainers/sources.md) |
| Version, tag and publish a bundle | [Release process](maintainers/releases.md) |
| Contribute, report a security problem or propose a skill | [Contributing](../CONTRIBUTING.md) · [Security](../SECURITY.md) · [Changelog](../CHANGELOG.md) |

## Judge

| Need | Read |
| --- | --- |
| Understand what the evaluation suite measures and what it does not | [Evidence](evidence.md) |
| Run evals or inspect recorded runs and limits | [Evaluation suite](../evals/README.md) |

## Reading paths

- **New user:** root README, concepts, installation, usage, then a worked example.
- **Working a change:** the activity you requested, [engineering artifacts](artifact-workflow.md) and the matching type reference.
- **Running a factory:** concepts, factory use, then the [ports](../plugins/sdlc/skills/system/references/ports/README.md).
- **Contributor:** contributing, concepts, the maintainer guide, the metadata reference, then the source catalogue.
- **Preparing a release:** changelog, release process, installation and the evaluation limits.

The [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) and the [type references](../plugins/sdlc/skills/artifacts/references/types/README.md) own artifact types, their contracts and their writing guidance. This page owns only the map of repository documentation.

Status statements describe the repository at the current revision. Evaluation records keep their dates and tested revisions; see [recorded evidence and limits](../evals/README.md#recorded-evidence-and-limits).
