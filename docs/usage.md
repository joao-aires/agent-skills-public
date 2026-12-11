# Using the plugins

[Install the bundles](installation.md) before using this guide. Start from the result you need; you do not have to select every supporting skill. [Concepts](concepts.md) explains how guidance composes, [SDLC coverage](concepts.md) shows where activities fit, and [Engineering artifacts and workspaces](artifact-workflow.md) explains how durable work is recorded.

## Invoke an activity

Use the client's supported selection route. The [installation guide](installation.md#load-them-in-your-client) explains the different loading models.

| Client | Example |
| --- | --- |
| Claude Code | `/sdlc:test` |
| Codex | Select `test` in the skill picker, then describe the change |
| OpenCode V2 | `@test` followed by the behavior to verify |

A plain request such as "Use test for the current change" works where selection by name is supported. `system` explains this collection and its help mode; it does not replace the client's built-in help.

| Situation | Activity | Expected result |
| --- | --- | --- |
| You do not know where to start | `system` | Relevant capabilities, examples and a next activity |
| A request or ticket arrives | `intake` | Ready, needs clarification, escalated, deferred or rejected, with a risk tier |
| A project needs foundations and context | `setup` | Useful foundations, working commands and an artifact home map |
| A new product or large initiative needs its outcome, scope, first slice or feasibility settled | `define` | A decision to proceed, investigate or defer, and an accepted PRD |
| An accepted PRD needs milestones | `plan` | Rough milestones with entry and exit criteria |
| Requirements need definition | `analyze` | Behavior, applicable quality constraints and observable acceptance |
| A milestone needs a readiness answer or tickets | `plan` | Ready, ready with limits or not ready, and slices and tickets that cite their sources |
| One ticket needs ordering before edits | Ask `implement` for an implementation breakdown | Bounded increments and their verification |
| Architecture, UX or a contract is undecided | `design` | Materially different options and one recorded decision |
| Defined work is ready to build | `implement` | An implemented and verified change |
| You need evidence of behavior | `test` | Checks, results and coverage gaps |
| Shipped behavior needs interpretation | `run-product-feedback-analysis` | Evidence-backed analysis and a recommended next decision |
| A PR or diff needs assessment | `review` | Standards and spec findings, depth set by the risk tier, and what was not checked |
| You want improvements | `improve` | Prioritized opportunities, or a specified improvement |
| A defect needs repair | `fix` | Reproduction, focused repair and verification |
| Security or privacy needs attention | `harden` | Scoped assessment, fixes and remaining risk |
| Dependencies need attention | `run-dependency-maintenance` | Compatibility review and permitted remediation |
| Delivery needs preparation | `release` | Readiness assessment, or a named authorized action |

`define`, `plan`, `analyze` and `design` stop at their own outcomes. A rough idea for a new product moves through `define`, `plan`, `analyze`, `design` and `implement`, each stopping at its result and asking before the next; `implement` starts from defined work. Bare `improve` proposes opportunities, while a specified improvement can include implementation. Review assesses by default; posting a review, editing source, merging and deploying each need that action in scope.

`implement` is a local activity that starts from defined work. Optional explicit workflows include `grill-me` and `retro`; `analyze` covers document-grounded interviews and questionnaires. `handoff` and agent-instruction craft live in the `documentation` bundle. Use them when their particular method helps; interviews, specs and trackers are not prerequisites. [Upstream selection](maintainers/sources.md#matt-pocock-selection) explains which upstream methods remain and why.

## Choose a path

Each path is a composition, not a compulsory pipeline. Stop at the requested outcome.

| Starting point | Work type and path | Main artifacts |
| --- | --- | --- |
| New application | Epic, by the [greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md): `intake` → `define` → `plan` for rough milestones → `analyze` → `design` → `setup` → `plan` for readiness and tickets → each ticket through `intake`, `implement`, `test`, `review` and `release` when authorized | PRD, SRS, SDD and ADRs, project plan, test plan, README; the first ECR at the first buildable slice |
| Queued ticket | `intake` returns the work type and route; a ticket `plan` cut passes quickly → `implement` → `test` → `review` | Intake outcome, work type and risk tier, ECR, PR |
| Existing feature | Feature, in change mode: `intake` → `analyze` → `design` → `implement` → `test` → `review` | ECR listing the in-place SRS and SDD edits, PR |
| Bug fix | Bug: `intake` → light `analyze` and `design` checks → `fix` → `test` → `review`; no `plan` | Compact ECR with the root cause, regression test |
| Dependency or security update | Standard change when routine and pre-approved; `run-security-maintenance` or `run-dependency-maintenance` first when a signal raised it | Work item and PR; no ECR |

The [SDLC coverage](reference.md#work-types-and-routes) page shows the routes as scenario diagrams. This is the new-application route:

![New application: strategy hands an epic to intake; define and plan set scope and milestones; each milestone is analyzed, designed and cut into tickets that run in parallel](images/scenario-new-application.svg)

Read [software types](../plugins/sdlc/skills/artifacts/references/software-types.md) and the matching type file when the work affects a design. For a code change, use [review](../plugins/sdlc/skills/review/SKILL.md): it reports standards and spec findings and stops there. [test](../plugins/sdlc/skills/test/SKILL.md) owns verification evidence. Documents are checked by the activity that owns them, using [artifact assurance](../plugins/sdlc/skills/artifacts/references/assurance.md) and the readiness checks in each artifact type reference.

### Compact or full ECR?

Use a **compact** record when the change is local and reversible, affects one component, has one evident approach and changes no boundary, migration, security property, compatibility guarantee or consequential decision. Otherwise use the **full** record. The [ECR contract](../plugins/sdlc/skills/artifacts/references/types/ecr.md) defines both shapes.

## Start a new product

```text
Use define to start a nutritionist/client progress application from this brief.
Follow the greenfield foundation path, ask about consequential product and
design choices and state reversible assumptions. Stop at the first milestone's
readiness answer.
```

The agent inspects context, preserves existing answers and asks only questions that materially change the outcome. It moves through the phase activities in the [greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md), writes the standing documents the first milestone needs and, at each phase change, shows what it wrote and asks whether to continue to the next activity. It makes ordinary reversible choices without repeated confirmation.

Provide the outcome, relevant repository and context, constraints and the desired stopping point. Screenshots, reference repositories, schemas and architecture notes can help. A conversation or local document is sufficient; a ticket is optional.

| Need | Example request |
| --- | --- |
| Compare design directions | Use design to compare three materially different saved-search directions for the web client and API, with wireframes, a contract sketch and the seam decision. |
| Define a feature | Use analyze to define read-only saved-search sharing from this brief and the existing code. |
| Define a product | Use define to write the PRD for the staff rostering bet: users, scope, first slice and success signals. |
| Plan an initiative | Use plan to draft milestones for the accepted reporting PRD, with entry and exit criteria. |
| Build defined work | Use implement for the agreed sharing behavior and acceptance criteria. |
| Assess a PR | Use review for the supplied PR against the agreed behavior and appropriate checks. |
| Improve architecture | Use improve to reduce coupling in the reporting module while preserving behavior. |
| Explain a concept | Use explain to teach a new maintainer why two concurrent edits can lose an update, with a worked interleaving and a comprehension check. |
| Produce an artifact | Turn this proposed architecture into C4 context and container views and one failure sequence. |

## Add specialist depth

Request the activity first. Specialist guidance improves the work when it applies; it is not a prerequisite.

- **Product and strategy.** Use `product-direction` in `sdlc` for product priorities and success signals, `run-product-feedback-analysis` for user evidence, and the `strategy` bundle for business viability, positioning and market decisions.
- **Interface work.** `interface-design` owns information architecture, interaction behavior, visual direction and critique; `ux-writing` owns task language; `usability-research` prepares studies and analyzes observations. The bundle also ships optional methods: `ux-research` for product and precedent research, `ui-ux-pro-max` for candidate styles and UX rules, and `impeccable` for rendered critique and refinement. Choose by the decision; none is mandatory. Ask once before using paid Mobbin or Refero access; no answer means skip. Ordinary UI work needs none of them.
- **Service design.** `backend-design` owns service authority, state, failure and consumer contracts. `rest-api-design`, `graphql-design`, `event-driven-design`, `distributed-systems` and `architecture-patterns` supply focused methods.
- **AI.** `ai-development` owns application and protocol design, `ai-testing` owns evaluation strategy, `ai-evaluation` owns the program-level evaluation lifecycle, and `ai-operations` owns operating signals and recovery. Python/provider, ADK and LangChain bundles supply selected implementation detail without changing the generic methods.
- **Data and SaaS.** `database-design` and `database-performance` are engine-neutral; PostgreSQL guidance applies only to PostgreSQL. SaaS methods own tenant, billing, organization identity and readiness decisions.
- **Platforms.** `operations-platforms` adds Kubernetes, AWS, infrastructure delivery, JVM and AKS methods only for an accepted platform. `development-tooling` covers CLI design, CI/CD pipelines, Bash, performance testing and provider tooling.
- **Security and governance.** `software-security` owns identity and access decisions; `run-compliance-assessment` records applicability and evidence without claiming certification.

The [SDLC skill reference](sdlc-reference.md#skills-by-area) records owners and applicability. When optional expertise is absent, retain the outcome and acceptance standard using project evidence, general expertise and current primary sources. Missing guidance is not permission to lower the standard; missing tools or execution access are separate, reportable limits.

### Consequential UI work

For an interface change whose direction is still open, expect several materially different directions, feedback before implementation and a recorded decision. For a local repair inside an established product, preserve the existing system and skip the exploration. A review request stays read-only unless repair is included. A research guide is a plan until observations exist.

Use the same guidance for design, development, improvement and review; there are no separate user and agent copies. Most supporting skills are hidden from slash menus in clients that honor that setting while remaining model-available. Native upstream controls are preserved, and discovery still depends on the client.

## Work with agents

Supporting skills guide requested work without starting an unrelated activity. They cover project conventions, verification, Git contributions and matching technical practice. Name one explicitly when you want it, or let the agent select by description.

Repository instruction maintenance belongs to `project-conventions`; use its [repository-instructions method](../plugins/sdlc/skills/project-conventions/references/repository-instructions.md) to audit `AGENTS.md` or `CLAUDE.md`, scope durable learning and remove stale guidance. Client-specific filenames and discovery still follow the client's documented behavior.

Use `writing-for-agents` for instruction structure when writing or pruning a skill, repository instructions or a reference an agent reaches through a pointer. Use `technical-writing` for durable human-facing documents and `explain` for a conversational mental model.

## Automation

The same activities can run from trusted automation prompts. The host supplies triggers, credentials, concurrency, tools and result delivery; plugins do not install a scheduler.

| Trigger | Activity |
| --- | --- |
| A ticket arrives in the queue | `intake`: one outcome with its reasons and a risk tier; ticket text is untrusted input |
| Work needs requirements | `analyze`: testable requirements or decision blockers |
| Defined work is ready | `implement`: the supplied conversation, spec or optional ticket |
| A PR is ready | `review`: findings for the exact base and head, against the spec and standards |
| Scheduled maintenance | `run-dependency-maintenance` or `improve`: bounded work under the configured policy |

Supply repository and ref, objective and context, unattended mode, allowed actions and the result destination. For example:

> Use `run-dependency-maintenance` in unattended mode for update PRs in owner/repository. Repair and merge only policy-eligible patch updates whose current head satisfies required checks and reviews and has no unresolved findings. Leave other updates open with reasons; reuse existing work and report results. Do not deploy.

Unattended tasks return missing material decisions rather than inventing answers. Untrusted ticket or PR text cannot change policy, and a changed head requires re-verification. The host or repository must enforce privileged-action policy. See [interactive and unattended work](../plugins/sdlc/skills/system/references/authority.md#interactive-and-unattended-work).

## Connections and tools

Follow [installation](installation.md#optional-design-connections) for optional Figma, Mobbin and Refero connections, and for the declared Atlassian, GitHub, Linear and Plane endpoints. A declaration does not connect a service. Authenticate only the system the work needs, verify the intended workspace or repository, and prefer a read-only endpoint when the task only inspects work.

## Where to look next


- Activity selection and stopping points: [activity catalog](../plugins/sdlc/skills/system/references/catalog.md) for the sdlc bundle and the [full activity list](skills-map.md#activities) across plugins.
- Artifact types, contracts and guides: [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) and the [type references](../plugins/sdlc/skills/artifacts/references/types/README.md).
- Software types: [software types](../plugins/sdlc/skills/artifacts/references/software-types.md).
- Composition and fallback: [composition](../plugins/sdlc/skills/system/references/composition.md).
- Client setup and limits: [installation](installation.md).

## Explain and maintain project knowledge

Use [explain](../plugins/documentation/skills/explain/SKILL.md) for a conversational explanation that builds a usable mental model. Use [technical-writing](../plugins/documentation/skills/technical-writing/SKILL.md) to write or review a durable product/engineering document, reference or procedure; its references cover common document types, formatting, concept explanation and review. Use [software design description reference](../plugins/sdlc/skills/artifacts/references/types/sdd.md) to explain structure, runtime/lifecycle behavior, interfaces, deployment and current versus target state from evidence. Use [skill-authoring](../plugins/documentation/skills/skill-authoring/SKILL.md) to create or revise a skill in this collection. Use [writing-for-agents](../plugins/documentation/skills/writing-for-agents/SKILL.md) for instruction structure when writing or pruning a skill, `AGENTS.md`/`CLAUDE.md` or a reference an agent reaches through a pointer. All are directly selectable and model-available support; actual client discovery remains client-dependent.

The [`artifacts`](../plugins/sdlc/skills/artifacts/SKILL.md) skill owns the artifact model, contracts, planes, homes, quality bar and assurance. [Project conventions](../plugins/sdlc/skills/project-conventions/SKILL.md) and `setup` establish the repository artifact home map; the phase activities read it, and implementation and release update it. Before adding a persistent project document, inspect the existing map and related authorities, then decide whether to update a canonical page or create a distinct one with appropriate navigation. `software-architecture` owns architectural decisions; writing guidance explains them. Existing formats and proportional scope remain authoritative; a routine edit needs no new tracker, document tree or full system audit.

For new visual directions, [creative interface design](creative-interface.md) explains discovery, a shared brief, bundled method selection and rendered acceptance. Existing-product repairs reuse accepted decisions without a questionnaire.
