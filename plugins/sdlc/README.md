# SDLC plugin: activities, artifacts and evidence

The `sdlc` plugin is the default Conditor bundle. It takes a product from an incoming request through requirements, design, implementation, verification, release and operation. It does not carry business strategy, writing craft, diagrams or stack-specific expertise; other plugins provide those. The [concepts page](https://github.com/joao-aires/agent-skills-public/blob/main/docs/concepts.md) explains the model and the [reference page](https://github.com/joao-aires/agent-skills-public/blob/main/docs/reference.md) lists phases, routes, documents and homes.

## Skills

Two shared skills hold the models. [system](skills/system/SKILL.md) owns how work moves: work types and routes with the greenfield path, stopping points and transitions, the [work record](skills/system/references/work-record.md) with its engagement state, handoff, composition and fallback, proportion, authority, delegation and dispatch, and the factory ports. [artifacts](skills/artifacts/SKILL.md) owns what work leaves behind: the artifact model, homes, one reference per document type, [software types](skills/artifacts/references/software-types.md), the quality bar and assurance.

| Group | Activities |
| --- | --- |
| Enter and plan | `intake` (work type, mode, risk tier and route), `setup` (foundations and the artifact home map), `define` (an accepted PRD), `plan` (milestones, readiness and tickets for an epic) |
| Define and build | `analyze` (testable requirements), `design` (an accepted decision before code), `implement` (a pushed, verified change), `fix` (a verified repair) |
| Verify and ship | `review`, `test`, `release`, `run-production-readiness-review` |
| Operate and improve | `run-quality-review` and `run-security-review` (work items, no code changes), `run-incident-response`, `run-postmortem`, `run-operations-review`, `run-dependency-maintenance`, `run-security-maintenance`, `run-compliance-assessment`, `run-product-feedback-analysis` |

The [activity catalog](skills/system/references/catalog.md) owns each activity's result and stopping point.

Methods deepen the activities: `product-direction`, `requirements-engineering`, `software-architecture`, `software-security`, `domain-modeling`, `research`, `prototype`, `application-configuration`, `project-conventions`, `testing-resilience` and `analyze-capacity-cost`. Workflows: `letsgo`, which switches a project on, `deliver`, which runs a milestone's ready tickets each on its own route, `git-contributions` and `retro`.

## Reading paths

1. **A request arrives:** `intake` returns the [route](skills/system/references/work-types.md). A feature runs `analyze`, `design`, `implement`, `test`, `review` and `release`. A bug gets light checks inside `intake` and goes to `fix`; an improvement has its quality goal set in `intake`, gets a real design and goes to `implement`. Every activity opens with an *At a glance* block: what it does first, what it produces, where it stops and what comes next.
2. **A new product:** follow the [greenfield foundation path](skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) from `define` to the first milestone's tickets, which [`deliver`](skills/deliver/SKILL.md) runs.
3. **A design decision:** read software types and the evidence each needs, compare options with the [option set](skills/design/references/option-set.md) and record the [design proposal](skills/artifacts/references/types/design-proposal.md).
4. **A document:** resolve its home with [artifact homes](skills/artifacts/references/homes.md), then follow its [type reference](skills/artifacts/references/types/README.md).

## Session bootstrap and the work record

The process is opt-in for each project. [`/letsgo`](skills/letsgo/SKILL.md) writes a `.conditor.md` file that switches a folder on, or a parent folder holding several repositories. There, a [session bootstrap](hooks/session-bootstrap.md) sends software work to `intake` and reminds the agent each turn to load the current step's skill. Elsewhere it only suggests `/letsgo` when the work looks meant to last. It is one text, delivered by `hooks/` (Claude Code and Cursor), `opencode/plugin.js` and `pi/extension.ts`; `CONDITOR_BOOTSTRAP=off` turns it off and `CONDITOR_BOOTSTRAP=on` acts as switched on. `intake` opens the [work record](skills/system/references/work-record.md), whose route line is the work's state.

## Expertise and fallback

Each step's subjects come from the work record's `Profile:` line (the kind of software, the areas touched and the stack) and from its own work, such as the sections it writes. Before writing, each step runs the [expertise search](skills/system/references/composition.md#search-expertise-per-section) as a visible step: the bundled [search script](skills/system/scripts/search-skills.sh) ranks every installed skill against those subjects, the step loads what applies or falls back to primary sources, and it fills its own line under the work record's `## Expertise by step`, which the step that opened the record wrote empty for each route step. Each document ends with `## Sources`: what each section rests on. Cross-plugin connections are declared in `## Composition` sections. Without matching expertise, activities keep the same outcome and acceptance.

## Documents and evidence by software type

The [artifact registry](skills/artifacts/references/artifact-registry.json) says which skill writes each document, which software types need it and which sections a type requires. `design` produces validation evidence for each component type in a milestone (a prototype, contract probe, evaluation set or usage examples), and `plan` does not call the milestone ready without it.

## Authority and optional tools

No skill grants permission to create issues, publish, merge, deploy or contact anyone beyond the requested scope; [authority](skills/system/references/authority.md) defines each level. [mcp.json](mcp.json) declares optional endpoints for Atlassian, GitHub, Linear and Plane. A declaration connects nothing: each server acts as the signed-in user once you connect it. [Installation](https://github.com/joao-aires/agent-skills-public/blob/main/docs/installation.md#optional-project-connections) lists the endpoints and read-only variants.

## Upstream sources

`tdd`, `diagnosing-bugs`, `codebase-design`, `grill-me` and `grilling` (which `grill-me` routes to) come from [mattpocock/skills](https://github.com/mattpocock/skills) through Agent Depot, with bodies and native controls unchanged. `implement` cites the upstream [mattpocock/skills implement](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/implement) (MIT) as a source; its body is not packaged.

## Maintenance

Skill bodies and references are the owning sources. The artifact catalog and software-type tables come from `artifact-registry.json` (`scripts/artifact_registry.py`), and the route tables from `work-types.json` (`scripts/work_types.py`). Bump `version` in `plugin.json` when packaged content changes. Update this README when a skill is added, removed or renamed, and record renames in the [changelog migration notes](https://github.com/joao-aires/agent-skills-public/blob/main/CHANGELOG.md#migration).
