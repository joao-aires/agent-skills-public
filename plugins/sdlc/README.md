# SDLC plugin: activities, artifacts and evidence

The `sdlc` plugin is the default Conditor bundle. It carries the activities that take a product from an incoming request through requirements, design, implementation, verification, release and operation, together with the two shared skills that hold its models: `system` for how work moves and `artifacts` for what work leaves behind. It does not carry business strategy, writing craft, diagrams or stack-specific expertise; other plugins provide those.

The model that applies across every plugin (activity, artifact and evidence; kinds of skill; how skills load and connect; authority) is on the [concepts page](https://github.com/joao-aires/agent-skills-public/blob/main/docs/concepts.md). This README covers only what `sdlc` adds.

## Purpose

Use `sdlc` when a coding agent should do scoped engineering work and leave records the next person can trust. Each activity states its outcome and stopping point, writes to a named document, and reports the evidence it gathered and what it did not check. Strategy work before the SDLC belongs to the `strategy` plugin; technical depth for a chosen stack comes from the stack plugins, found by capability.

## Conceptual model

| Concept | Question it answers | Owner |
| --- | --- | --- |
| Activity | What work is requested, and where does it stop? | [`system`](skills/system/SKILL.md) and the [activity catalog](skills/system/references/catalog.md) |
| Artifact | What durable output is produced, and what must it contain? | [`artifacts`](skills/artifacts/SKILL.md) and the [artifact catalog](skills/artifacts/references/catalog.md) |
| Work type | What kind of work was asked for, and which route, depth and records follow? | [Work types](skills/system/references/work-types.md) and its [data](skills/system/references/work-types.json) |
| Mode | Does the work build a baseline or change an accepted one? | [Work types](skills/system/references/work-types.md#mode-build-or-change-a-baseline) |
| Standing document or change record | Does it describe the whole product or one change? | [Artifact catalog](skills/artifacts/references/catalog.md#standing-documents-and-change-records) |
| Plane | What is the artifact's primary role? | [Artifact model](skills/artifacts/references/model.md) |
| Home | Where does the authoritative copy live? | [Artifact homes](skills/artifacts/references/homes.md) |
| Relation | How does one artifact depend on another? | [Artifact model](skills/artifacts/references/model.md) |
| Software type | What kind of component is being designed? | [Software types](skills/artifacts/references/software-types.md) |
| Engagement state | Which thread has focus, which are open, what was reopened? | [Engagement state](skills/system/references/engagement-state.md) |
| Evidence | What supports the claim, and what is still unverified? | [Quality bar](skills/artifacts/references/quality-bar.md) and [assurance](skills/artifacts/references/assurance.md) |

### Activities

An activity has the same explicit shape every time.

| Field | Question |
| --- | --- |
| Intent | What outcome does the requester want? |
| Entry conditions | What must be known or decided first? |
| Output | What does the requester have afterward? |
| Stopping point | Where does the activity deliberately stop? |
| Authority | What may it read, write, publish, merge or deploy? |
| Artifacts | Which types does it produce or read? |
| Supporting methods | Which disciplines may deepen the work? |
| Evidence | What shows it is complete? |
| Transitions | What can follow, and what must not start silently? |

[Transitions](skills/system/references/transitions.md) and the [phase handoff matrix](skills/system/references/handoff.md) own what moves between activities. [Authority](skills/system/references/authority.md) owns action scope and unattended work. [Project fit](skills/system/references/project-fit.md) keeps the work proportionate.

### Artifacts

An artifact is a durable, addressable unit of intent, knowledge, implementation or evidence. Each one has an identity, a type, a primary plane, a home, an authority, a maturity, a reader, a contract, relations, evidence, a freshness trigger and an access boundary. The [artifact model](skills/artifacts/references/model.md) defines each field.

Two sets matter most:

- **Standing documents** describe the product: PRD, software requirements specification, software design description (arc42), API specification, security and privacy design, test plan, UX/UI design specification, ADRs, project plan and the developer guide. Each starts proposed and becomes accepted. For a new product they are written per milestone, not all up front.
- **Change records** describe one change: the ECR, issue, pull request and release note. The ECR points at requirement IDs and design sections instead of restating them, and updates the standing documents it affects.

There are no topic documents. A permission model or an ontology is a section of one of the standing documents.

### Planes

A plane is the artifact's primary role, not a storage location.

| Plane | Role | Example artifacts |
| --- | --- | --- |
| Intent | Why and what to pursue | PRD, SRS, roadmap, product feedback analysis |
| Coordination | Track a change, its decisions and evidence | ECR, research report, RFC, issue, PR, project plan |
| System knowledge | Explain the system | Software design description, API specification, data model, ADRs, runbooks |
| Implementation | Build and verify the system | Code, tests, migrations, configuration |
| Delivery and operations | Release and operate | Release notes, deployment records, incidents, postmortems |
| Entry and knowledge | Help someone start or learn | README, developer guide, tutorials, glossary |

An artifact has one primary plane and may relate to others. A PR is coordination first and delivery evidence second; a test suite is implementation first and verification evidence second.

### Homes

A home is where the authoritative copy lives, and it is separate from the plane. The same type can move homes without changing its contract. Each project records its homes in a repository artifact home map: a short pointer in `AGENTS.md` and the full map in `docs/README.md` or `docs/artifact-homes.md`. For each type the map names the home, the owner, the update trigger and the access boundary. `setup` establishes or verifies the map; the phase activities read it. A missing map is a project-foundation gap, not a reason to pick an arbitrary `docs/` path.

### The artifact graph

Relations use a fixed vocabulary: `derives_from`, `informs`, `decides`, `proposes`, `implements`, `verifies`, `documents`, `projects`, `supersedes`, `releases` and `operates`. Read each line as "subject relation object".

```text
ECR                  ──derives_from──▶ PRD, SRS requirement IDs
RFC, design proposal ──proposes──────▶ the design for the ECR
ADR                  ──decides───────▶ a choice the ECR and SDD depend on
issue, PR            ──projects──────▶ the ECR, for a tracker or reviewer
code, tests          ──implements────▶ the accepted change in the ECR
CI and runtime data  ──verifies──────▶ the behavior the ECR claims
SDD, runbook         ──documents─────▶ the implemented system
release note         ──releases──────▶ the change to a target
```

The ECR is the working record of a change, but every node is an artifact with its own authority and evidence. Code and tests are not appendices to the ECR, and repository documents are not copies of it.

### Requirements on an artifact

| Layer | Examples | Owner |
| --- | --- | --- |
| Functional | Purpose, authority, required sections, status, evidence, relations, update rules | The type reference and the domain method |
| Shared floor | Self-contained context, readable structure, resolvable links, render fidelity, one authority | [Quality bar](skills/artifacts/references/quality-bar.md) |
| Writing craft | Reader modeling, explanation, examples, precision, navigation | Writing-craft expertise, such as the `documentation` plugin |

A type reference states what the artifact must achieve. Craft guidance teaches how to achieve it. There is no universal template: a PRD, an ADR and a runbook have different functional requirements.

## Responsibilities

The [activity catalog](skills/system/references/catalog.md) owns default results and stopping points, and the [artifact catalog](skills/artifacts/references/catalog.md) owns types. The tables below locate each skill.

### Shared models

| Skill | Owns |
| --- | --- |
| [system](skills/system/SKILL.md) | Activity selection, stopping points, transitions, engagement state, delegation and dispatch, composition and fallback, authority, project fit, the greenfield foundation path, run review and the factory ports |
| [artifacts](skills/artifacts/SKILL.md) | The artifact model, planes, relations and homes; one reference per type with its contract, guide and example; software types; the quality bar and assurance |

### Activities

| Activity | Owns |
| --- | --- |
| `intake` | The front door for every request, ticket or signal: the outcome (ready, needs clarification, escalated, deferred or rejected), the work type, mode, risk tier and route |
| `setup` | Project foundations, commands and the artifact home map |
| `define` | The product decision for a new product or large initiative, recorded in an accepted PRD: outcome, scope, first slice and milestone order |
| `plan` | For an epic only: rough milestones from the PRD, then, milestone by milestone, readiness and tickets in the work-order shape |
| `analyze` | Testable requirements and observable acceptance in the SRS or ECR, by elicitation or synthesis |
| `design` | Options and an accepted, limited or blocked design decision before code |
| `implement` | A pushed change for one ticket, with green checks and every review comment settled |
| `review` | Standards and spec findings for a code change, depth set by the risk tier |
| `test` | Checks, observations, results and coverage gaps |
| `release` | A prepared readiness assessment or an authorized delivery |
| `run-production-readiness-review` | A scoped readiness verdict or precise gaps |
| `fix` | A diagnosed, verified repair and handoff |
| `improve` | Prioritized findings or a focused implementation for an explicit objective |
| `harden` | Scoped security and privacy fixes and residual risk |
| `run-dependency-maintenance` | Per-item compatibility evidence and disposition for updates |
| `run-incident-response` | A stabilized service with evidence and handover |
| `run-security-maintenance` | Verified rotation, revocation or patched targets |
| `run-operations-review` | Prioritized operational findings and bounded actions |
| `run-postmortem` | A reviewed postmortem with verified actions |
| `run-product-feedback-analysis` | Scoped product evidence, findings and the next decision from existing feedback |
| `run-compliance-assessment` | An assurance assessment, including DPIAs: applicability, control evidence, gaps and disposition |

### Methods and workflows

| Skill | Kind | Owns |
| --- | --- | --- |
| `software-architecture` | method | Strategic architecture and tactical system design, including quality attributes, observability, capacity and recovery |
| `software-security` | method | Trust boundaries, authority placement and security and privacy decisions |
| `requirements-engineering` | method | Elicitation, measurable constraints, conflict validation and acceptance links |
| `product-direction` | method | The product problem, priority, first useful slice and success signal within accepted strategy |
| `domain-modeling` | method | Domain language, boundaries and model decisions |
| `research` | method | Decision-oriented investigation and evidence |
| `prototype` | method | Time-boxed exploration that answers a named design question |
| `application-configuration` | method | Configuration precedence, validation, secrets and reload behavior |
| `project-conventions` | method | Repository foundations and placement conventions |
| `testing-resilience` | method | Failure, recovery and degradation verification |
| `analyze-capacity-cost` | method | Capacity and cost evidence for operational decisions |
| `git-contributions` | workflow | Worktree, verification, commit, push and PR mechanics; the [PR reference](skills/artifacts/references/types/pr.md) owns the PR's content |
| `retro` | workflow | Retrospective learning from a coding session |

### Acquired skills

`tdd`, `diagnosing-bugs` and `codebase-design` are upstream methods. `grill-me` is the upstream interview workflow and routes to `grilling`, which is hidden from the slash-command list. All five arrive through Agent Depot with their upstream bodies and native controls unchanged. Interviews grounded in project documents and asynchronous questionnaires are guidance in `analyze`'s elicit mode.

## How it materialized

| Model element | Implementation |
| --- | --- |
| Activity catalog, transitions, handoff matrix | `skills/system/references/catalog.md`, `transitions.md`, `handoff.md` |
| Engagement state, delegation, dispatch | `skills/system/references/engagement-state.md`, `delegation.md`, `dispatch.md` |
| Greenfield foundation path | [`skills/system/references/greenfield.md`](skills/system/references/greenfield.md) |
| Work types, routes and signals | [`work-types.json`](skills/system/references/work-types.json), rendered into the [work-types reference](skills/system/references/work-types.md) and the artifact catalog's records by work type by `scripts/work_types.py` |
| Factory ports | JSON Schemas in [`skills/system/references/ports/`](skills/system/references/ports/README.md), checked by `scripts/ports.py` |
| Artifact types and their references | `skills/artifacts/references/types/`, listed in the generated [catalog](skills/artifacts/references/catalog.md) from `artifact-registry.json` |
| Software types | [`skills/artifacts/references/software-types.md`](skills/artifacts/references/software-types.md) and one file per type |
| Coordination storage | `skills/artifacts/references/storage/`: discovery, identity, persistence, revisions and provider limits for the ECR and research reports |
| Design options, validation and review | [design](skills/design/SKILL.md), its [option set](skills/design/references/option-set.md), [design validation](skills/design/references/design-validation.md), [design review](skills/design/references/design-review.md) and the [design proposal reference](skills/artifacts/references/types/design-proposal.md) |
| Milestones, readiness and breakdown | [plan](skills/plan/SKILL.md) and the [project plan reference](skills/artifacts/references/types/project-plan.md) |

## Reading paths

1. **A request arrives:** `intake` decides the outcome, work type, mode and risk tier and returns the route → for a feature, `analyze` writes testable requirements → `design` → `implement` → `review` and `test` → `release` when authorized. A bug takes light analysis and design checks and goes to `fix`; it never needs `plan`.
2. **A new product (an epic):** follow the [greenfield foundation path](skills/system/references/greenfield.md): `define` sets the purpose in the PRD → `plan` drafts rough milestones → `analyze` and `design` write the proposed SRS, SDD and ADRs the first milestone needs → `setup` lays the foundations → `plan` answers "are we ready?" and cuts the milestone into tickets.
3. **A design decision:** read [software types](skills/artifacts/references/software-types.md) → compare options with the [option set](skills/design/references/option-set.md) → record the [design proposal](skills/artifacts/references/types/design-proposal.md) → validate and hand off through [design review](skills/design/references/design-review.md).
4. **A repository document:** read the project's artifact home map → choose the type in the [artifact catalog](skills/artifacts/references/catalog.md) → follow its [type reference](skills/artifacts/references/types/README.md) → apply the [quality bar](skills/artifacts/references/quality-bar.md).
5. **A signal from operation:** the activity that processes it, named in the [signals table](skills/system/references/work-types.md#signals-that-start-maintenance-work), turns it into work for `intake`. `run-incident-response` stabilizes a live service and `run-postmortem` records what was learned. Advisories, analytics and recurring causes go through their maintenance activity first.

## Boundaries

This is guidance, not an executable gate. Package checks establish structure, links and packaging; they do not establish agent adherence, application behavior or deployment. A compact artifact can pass and a long one can fail: the test is whether the reader can decide and act.

## Authority and optional tools

The activities and artifact model grant no permission to create issues, publish documents, merge, deploy or reach providers beyond the requested scope. [Authority](skills/system/references/authority.md) defines each level.

The plugin declares optional hosted endpoints for common project-management systems in [mcp.json](mcp.json):

| System | Endpoint | Authentication |
| --- | --- | --- |
| Atlassian (Jira, Confluence, Bitbucket) | `https://mcp.atlassian.com/v2/mcp` | OAuth 2.1 |
| GitHub, including Projects | `https://api.githubcopilot.com/mcp/` | OAuth or a personal access token |
| Linear | `https://mcp.linear.app/mcp` | OAuth 2.1 |
| Plane | `https://mcp.plane.so/http/mcp` | OAuth |

Each server acts as the signed-in user and inherits that account's permissions. Declaring an endpoint does not connect it or grant write authority. Connect only when the work needs that system, check the workspace, project or repository before changing work items, and use the narrowest account and scopes the task allows. Linear also exposes a read-only endpoint at `https://mcp.linear.app/mcp/readonly`. GitHub exposes read-only variants such as `https://api.githubcopilot.com/mcp/readonly`; the declared `X-MCP-Toolsets: default,projects` header adds Projects tools to its default set.

## Maintenance

- Skill bodies and references are the owning sources. The artifact catalog tables, including the standing set, are generated from `artifact-registry.json` by `scripts/artifact_registry.py`. The skill graph and skills map are generated by their own scripts.
- Bump `version` in `plugin.json` when packaged content changes.
- Update this README when a skill is added, removed or renamed, or when the activity or artifact model changes. Record renamed skills in the [migration guide](https://github.com/joao-aires/agent-skills-public/blob/main/docs/migration.md).
- `implement` cites the upstream [mattpocock/skills implement](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/implement) (MIT) as a source. Its body is not packaged.
- The user guide for artifacts is [engineering artifacts and workspaces](https://github.com/joao-aires/agent-skills-public/blob/main/docs/artifact-workflow.md).
