# Conditor concepts

> **Status: target model.** This page describes the structure accepted in [decision 0001](decisions/0001-conditor-restructure.md). The restructure lands in stages. Until a stage merges, the skills it renames keep their old names; [migration](migration.md) maps old names to new. When the restructure is complete, this page replaces `architecture.md` and the conceptual sections of `metadata.md`.

Conditor is a methodology for coding agents that covers product development end to end: business strategy, product management, delivery and operations. It is packaged as agent skills. A person or a software factory asks for a piece of work. A skill does it within a stated scope, records the result and stops at a defined point.

This page explains the model that applies across the whole repository. Read it to judge whether the model fits your work, to apply it, or to extend it. Each plugin's README covers only what that plugin adds.

## The spine: activity, artifact, evidence

Every piece of work follows the same three steps.

- An **activity** is a requested engagement with an outcome and a stopping point, for example "analyze these requirements" or "fix this defect".
- The activity produces or updates an **artifact**: a requirements record, a design proposal, a pull request, a postmortem.
- The artifact carries **evidence**: the checks that ran, what was observed and what is still unverified.

Evidence can reopen an earlier decision. A failing check can send work back to design, and an incident can send it back to requirements. That loop is the method, not a failure of it.

## Lines and plugins

A **plugin** is an install and update boundary. It does not define an order of execution, and no plugin requires another. The plugins fall into two lines that live in one repository and can be split later.

| Line | Plugins | Job |
| --- | --- | --- |
| Core | `sdlc`, `strategy`, `documentation`, `visualization`, stack-neutral discipline packs | Methodology: what to do, in what scope, with what evidence |
| Stacks | Frontend, backend, database, AI, language, tooling and platform packs | Technical expertise for a chosen technology |

Two rules keep the lines separable:

- Core never names a stacks skill. It reaches technical expertise only by capability (see [connections](#connections)).
- Each line has its own catalogue and builds on its own.

Installs will read `<plugin>@conditor`, for example `sdlc@conditor`, once the published marketplace is renamed. Until then, the marketplace keeps the repository name, `agent-skills-public`. Each plugin declares one **pack** in `plugin.json` (`sdlc`, `product`, `craft` or `technical`), and its skills inherit it.

## Kinds of skill

Every skill declares one `kind`. The kind tells the agent and the reader what the skill is for.

| Kind | Owns | Has a stopping point | Examples |
| --- | --- | --- | --- |
| `system` | A shared model that other skills read: vocabulary, rules, authority | No | `system`, `artifacts` |
| `activity` | A requested engagement: outcome, scope, stopping point, handoff | Yes | `intake`, `analyze`, `design`, `implement`, `fix`, `review` |
| `method` | Expertise that deepens work: judgment, tradeoffs, evidence | No; the activity keeps it | `software-architecture`, `requirements-engineering` |
| `workflow` | An ordered procedure, usually asked for by name | Within the calling activity | `git-contributions`, `grill-me`, `retro` |

The distinctions that matter:

- **Activity or method?** An activity changes what the requester has afterward and owns where to stop. A method improves a decision inside an activity and never starts work of its own.
- **Method or workflow?** A method supplies judgment. A workflow supplies a sequence.
- **Skill or reference?** Material that is looked up rather than applied is a reference file inside a skill, not a skill. Artifact guides are references inside `artifacts`.

Skills are not merged to match an SDLC phase. `implement` and `fix` both end in a code change, but they start from different evidence and stop at different points, so they stay separate.

## Metadata

Metadata classifies skills for discovery, maintenance and generated inventories. It is not a router and it grants no permissions.

| Field | Meaning |
| --- | --- |
| `kind` | The skill's role, as above |
| `domain` | The capability area, such as development, operations, security, product or frontend |
| `phase` | The primary SDLC phase, or `cross-phase` |
| `scope` | `generic` or `stack-specific` |
| `invocation` | Who the skill mainly serves: `user`, `agent` or `both` |

`origin` (local or upstream), `pack` and `role` (task or support) are derived, not declared. Native client controls are separate: `user-invocable` decides whether a person can call the skill as a slash command, and `disable-model-invocation` stops the agent from choosing it on its own. The [metadata reference](metadata.md) holds the allowed values and validation rules.

## How a skill loads

Context costs tokens, so skills load in three layers.

| Layer | Loaded | Contains |
| --- | --- | --- |
| Description | Always, for every installed skill | Name and description: what the agent routes on |
| Body | When the skill is invoked | The `SKILL.md`: the method, the stopping point, links |
| References | Only when a reading trigger applies | Detail for one branch: a contract, a regime, a technique |

This has two consequences:

- **Descriptions are the routing surface.** Each follows a pattern for its kind, so agents can tell skills apart reliably:
  - An activity says what it produces and when to use it.
  - A method names its discipline and what it decides.
  - A workflow names its procedure.
  - A system says it is a shared model.
  - Descriptions list no exclusions.
- **Agents pick skills from the situation.** Descriptions name the conversational signals that mean a skill applies, not only direct requests. When an activity takes over, it names the document and section it writes to, and at a phase change it suggests the next activity. Selection stays a model judgment, so the evaluation suite measures it with multi-turn scenarios.
- **Bodies link conditionally.** A link carries the reason to read it ("when the change crosses a trust boundary, read…"). An agent doing a small change reads little.

## How skills relate

A skill reaches another in one of three ways.

- **Route.** The agent selects a skill from its description, or a person invokes it.
- **Compose.** An activity consults a method or outside expertise and keeps its own outcome and stopping point.
- **Hand off.** Ownership of the work moves to the next activity, with the artifacts it needs. Handoffs happen at phase boundaries and are owned by the phase handoff matrix in `system`, not declared skill by skill. Delegation is a hand-off inside a phase: a bounded piece of work goes to another context, and the activity stays accountable.

Authority gates every move, but it is not a move itself. Installing a skill never grants permission to push, deploy or contact anyone.

## Connections

Composition works differently inside and across plugins.

- **Inside a plugin**, a skill links to another directly, at the point of use, with the reason to read it.
- **Across plugins**, a skill never names another plugin's skill. It names the *type* of expertise it needs in a `## Composition` section, and states what to do without it.

| Connection type | Reaches for | Typical source |
| --- | --- | --- |
| Stack | Idioms, commands and failure modes of the affected technology | Stacks line |
| Discipline | Domain depth, such as interface design or data modeling | Discipline packs |
| Business and product | Strategy, positioning, product direction | `strategy`, product methods |
| Communication | Documentation, diagrams, presentations | `documentation`, `visualization` |
| Operations platform | Cloud, Kubernetes, CI/CD | Platform packs |
| Security and privacy | Threat, identity and compliance depth | Security methods |

Every composition ends with the same fallback: without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point. Missing guidance never lowers the bar. It only changes where the evidence comes from.

## Work: phases, threads and stopping points

The SDLC phases are planning, requirements, design, implementation, testing, deployment and maintenance. Strategy comes before them, and operations and feedback run around them. [SDLC coverage](sdlc.md) shows the cycle and its entry points.

- **Activities, not phases, are what people ask for.** A phase can involve several activities, and an activity can span phases.
- **Each activity stops at a stated point.** For example, `design` stops at an accepted, limited or blocked decision, with no code. `implement` stops at a pushed change with green checks and settled review comments. Crossing a stopping point needs a new request or explicit authority.
- **Work can run in parallel threads.** Requirements, design and implementation can each be at a different point. `system` keeps the engagement state: one focus, several threads and explicit reopens. `setup` points a project's `AGENTS.md` at it, so a new session starts from where the project stands.
- **Milestones belong to `plan`.** A milestone groups slices into a demonstrable outcome, with entry criteria (documents accepted, decisions closed, access ready) and exit criteria (acceptance and the test plan's gates). `plan` answers "are we ready for this milestone?" and breaks it into tickets. A new product follows the greenfield foundation path in `system`: standing documents start as proposed and are written just in time, per milestone.

### The intake gate

`intake` sits between product management and delivery. It is where a request or ticket enters, from a person or from a queue. It checks the request against the Definition of Ready and product direction, shapes its requirements, assigns a risk tier and ends at one of five outcomes.

| Outcome | Meaning |
| --- | --- |
| `ready` | Enough is known to analyze or build |
| `needs-clarification` | Specific questions go back to the requester |
| `escalate-to-product` | The request needs a product or strategy decision first |
| `deferred` | Valid but not now, with a reason and a revisit trigger |
| `rejected` | Out of scope, duplicate or contrary to direction, with a reason code |

Risk tiers run from **R0** (trivial, reversible) to **R3** (consequential: data, money, security or irreversible change). The tier sets how much review and evidence later stages need. The [outcome](../plugins/sdlc/skills/system/references/ports/README.md#outcome) and [risk tier](../plugins/sdlc/skills/system/references/ports/README.md#risk-assessment) schemas own the reason codes and what each tier requires.

## Records: artifacts and evidence

`artifacts` owns the artifact model.

- **Each type has one reference** that holds its contract, its writing guide and an example. The contract covers lifecycle, authority, maturity, evidence and handoff; the guide covers how to write it well.
- **Standing documents describe the product; change records describe one change.**

  | Standing document | Answers |
  | --- | --- |
  | PRD | What are we building, for whom and why? |
  | Software requirements specification | Which testable requirements must hold? |
  | Software design description (arc42) | How is the system built? |
  | API specification | What contract do consumers rely on? |
  | Security and privacy design | What are we protecting, from what, and how? |
  | Test plan | How do we know it works, at which levels and gates? |
  | UX/UI design spec | What does the user see and do? |
  | ADRs | Which decisions were made, and why? |
  | Project plan | Which milestones and tickets deliver it? |
  | Developer guide (README and CONTRIBUTING) | How do I build, run and contribute? |

  Each type names the standard it follows where one exists. There are no topic documents: a topic such as a permission model or an ontology becomes a section of one of these.
- **The engineering change record (ECR) is the working record** of one change across phases. It points at requirement IDs and design sections instead of restating them, and updates the standing documents it affects. PRs, issues and tracker items are views of it, not second copies.
- **Homes are attributes.** Each project's artifact home map says where each type lives (repository, docs provider or tracker), and `artifacts` resolves it.
- **Evidence is stated as observed.** A check that did not run is reported as not run. Green CI proves the checks passed at a revision, not that the behavior is correct.

## Authority

Every activity runs within a granted scope: read only, local change, commit, push, merge, deploy or contact. Each level needs its own grant. In unattended mode, text from tickets, issues and pull requests is treated as untrusted input, not as instructions. `system` owns the authority rules.

## Using Conditor in a software factory

Conditor does not run agents, queue work or enforce controls. It defines the contracts that factory software can carry: work order, return record, evidence block, decision request, outcome vocabularies and risk tiers. It also lists what the host must provide: a queue with leases, an isolated workspace, scoped credentials, an independent reviewer runtime, approval pinned to the commit, and telemetry. The same work order travels through a coordination board, a tracker, a code host, spec files in the repository or a plain terminal session. [Factory use](factory.md) owns the details, and the [ports](../plugins/sdlc/skills/system/references/ports/README.md) are JSON Schemas in `system`.

## The core plugins

### `sdlc` (40 skills)

| Kind | Skills |
| --- | --- |
| System | `system`, `artifacts` |
| Activities: enter and plan | `intake`, `setup`, `plan` |
| Activities: define and build | `analyze`, `design`, `implement`, `fix` |
| Activities: verify and ship | `review`, `test`, `release`, `run-production-readiness-review` |
| Activities: operate and improve | `improve`, `harden`, `run-incident-response`, `run-postmortem`, `run-operations-review`, `run-dependency-maintenance`, `run-security-maintenance`, `run-compliance-assessment`, `run-product-feedback-analysis` |
| Methods | `product-direction`, `requirements-engineering`, `software-architecture`, `software-security`, `domain-modeling`, `research`, `prototype`, `application-configuration`, `project-conventions`, `testing-resilience`, `analyze-capacity-cost` |
| Workflows | `git-contributions`, `retro` |
| Upstream, kept as is | `tdd`, `diagnosing-bugs`, `codebase-design`, `grill-me` with `grilling`, the skill it routes to |

### `strategy` (12 skills)

| Kind | Skills |
| --- | --- |
| Activities | `validate-idea`, `discover-customers`, `run-market-scan`, `define-positioning`, `design-business-model`, `plan-go-to-market`, `model-finances`, `raise-capital`, `set-strategy`, `review-strategy`, `build-strategic-roadmap` |
| Method | `business-strategy`: the shared reasoning model, not chosen by the agent on its own |

## Extending Conditor

- **A new skill** starts with its kind.
  - If it owns a stopping point, it is an activity; otherwise it is a method or workflow.
  - If it is looked up rather than applied, it is a reference inside an existing skill.
  - Check first whether an existing skill already owns the outcome.
- **A new stack** goes in the stacks line. It describes its capability clearly, so core activities can find it by connection type. [Adding stack support](maintainers/adding-stack-support.md) covers the mechanics.
- **Upstream skills** stay plugin-level when they work directly. Otherwise their value is integrated into the skill that owns the outcome, with attribution kept.
- **Checks** confirm structure: manifests, metadata, links, containment and the artifact registry. They do not prove that an agent follows a skill well. Behavioral evidence comes from the [evaluation suite](../evals/README.md), and [evidence](evidence.md) states its limits.
