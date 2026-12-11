# SDLC coverage

The collection supports seven lifecycle outcomes: **planning, requirements, design, implementation, testing, deployment and maintenance**. These are outcomes, not stage gates or required skill invocations. Enter where an outcome is missing and revisit earlier decisions when evidence changes them. [Usage](usage.md#choose-a-path) shows common task compositions, and the [skill reference](sdlc-reference.md#skills-by-area) is the lookup catalogue.

![The seven phases as a loop, each with its activities, entered through intake, with review as the gate from implementation to testing, methods in the center, feedback and reopens](images/lifecycle-cycle.svg)

## Work in parallel threads

Work is not a single pipeline. Requirements, design, implementation and testing can run at the same time, and evidence can reopen an earlier decision. One focus is active at a time. Other threads remain open.

![Parallel requirements, design, implementation, testing and operations threads with one focus and reopen paths](images/lifecycle-threads.svg)

The lanes read as follows. Requirements frame outcome and acceptance. Design compares options, links artifacts and records the decision. Implementation builds and checks. Testing produces evidence and review findings. Operations releases, observes and learns. A missing state reopens design, a contradiction reopens the decision, and operating evidence can reopen requirements or design. [Engagement state](../plugins/sdlc/skills/system/references/engagement-state.md) defines the record for focus, threads and reopens.

Every phase starts by checking its inputs, deciding what work is needed and identifying the evidence or decision the next person will need. Scale that preparation to the uncertainty. During implementation, break agreed requirements and design into deliverable increments, dependencies and checks. The [implementation preparation method](../plugins/sdlc/skills/system/references/implementation-preparation.md) supports requests that stop at a breakdown.

| Part of the cycle diagram | How it contributes |
| --- | --- |
| Product, strategy and `intake` | Product direction and strategy select users, problems, priorities and success signals; `intake` decides whether a request is ready to enter, classifies its work type and returns its route |
| Phases | Each phase lists the activities whose metadata places them there, so the labels follow the skills |
| Maintenance | `fix`, `improve`, `harden` and `run-dependency-maintenance` are maintenance work (corrective, perfective or adaptive, and preventive) and also start during delivery when a defect, weakness or due update turns up. `run-product-feedback-analysis` turns post-release evidence into input for product decisions, and `run-compliance-assessment` gives periodic assurance and can also run before a release or at design time |
| Review gate | `review` closes implementation before merge; it sits on the step to testing, not inside it |
| Methods in the center | Methods such as requirements engineering, architecture, security and resilience deepen the work in any phase |
| Red paths | Feedback returns to product and strategy; evidence reopens requirements or design |

Reuse accepted decisions, contracts, instructions and evidence, and update their canonical owners as they change. Choose technical and domain expertise by the actual engineering concern and the accepted stack, not by assuming a language or framework. Activity labels are directly requested work and method labels are supporting expertise. They are examples, not a dependency graph. The agent still respects user scope, runtime access, credentials and separate authorization for deployment or production actions.

## Entry points

| Need or missing outcome | Entry point |
| --- | --- |
| Business direction | `business-strategy` |
| Product definition: users, scope, first slice and the PRD | [define](../plugins/sdlc/skills/define/SKILL.md), supported by [product-direction](../plugins/sdlc/skills/product-direction/SKILL.md) |
| Engineering requirements and acceptance | [analyze](../plugins/sdlc/skills/analyze/SKILL.md), supported by [requirements-engineering](../plugins/sdlc/skills/requirements-engineering/SKILL.md) when substantive |
| Architecture, user experience or a contract | `design`, with `software-architecture`, `interface-design` or `backend-design` expertise when applicable |
| Milestones, milestone readiness or tickets for an epic | `plan` |
| Ordering the work inside one ticket | Ask `implement` for an implementation breakdown |
| Build an already-defined change | `implement` |
| Any request, ticket or signal that may enter delivery | `intake`, which returns the work type and route |
| Behavior checks and change assessment | `test` for evidence and `review` for code findings |
| Delivery readiness or a named authorized deployment | `release` |
| A live incident or restoration | [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md), with recovery expertise as applicable |
| Proactive improvement or upkeep | `improve`, `run-dependency-maintenance`, `run-operations-review`, `run-security-maintenance`, with [observability and monitoring](../plugins/sdlc/skills/software-architecture/references/observability-and-monitoring.md) as supporting detail |
| Project foundations or activity selection | `setup`, `system` |

## Work types and their routes

`intake` classifies each request by [work type](concepts.md#work-types-what-kind-of-work-and-its-route) and returns the route: which activities run, at what depth, and which artifacts they create or update. Reuse accepted context and reopen only the decisions a route affects. The [work-types reference](../plugins/sdlc/skills/system/references/work-types.md) owns every route; the scenarios below show four of them.

| Starting situation | Work type | Route and stopping points |
| --- | --- | --- |
| New application or roadmap bet | Epic | `intake` → `define` (PRD) → `plan` (rough milestones) → per milestone `analyze`, `design` and `plan` (readiness and tickets); each ticket returns to `intake`. A new product follows the [greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md) |
| Company product request that fits one ticket | Feature | `intake` → `analyze` → `design` → `implement` → `test` → `review` → `release` as authorized; change mode edits the SRS and SDD in place |
| Refactor, performance or hardening | Improvement | `analyze` the quality goal and preserved contracts → `design` the migration boundary → `improve` or `harden` in compatible increments with rollback and checks |
| Customer report or known defect | Bug | Light `analyze` and `design` checks, then `fix` with a regression test. No `plan` |
| Pre-approved routine change | Standard change | Confirm it is routine, then `implement` → `test` → `review` → `release`. No ECR |
| Open technical question | Spike | Stops at an ADR, design section or prototype and returns new work items to `intake`. Nothing ships |
| Live incident | Incident, then emergency fix | `run-incident-response` restores service; the postmortem sends the backfilled ECR and follow-ups through `intake` |

![New application: strategy hands an epic to intake; define and plan set scope and milestones; each milestone is analyzed, designed and cut into tickets that run in parallel](images/scenario-new-application.svg)

![Bug from a customer: a support report goes through intake, light analysis and design checks, fix with a regression test, test, review and release, with no plan](images/scenario-bug.svg)

![Incident: an alert goes to incident response, an emergency fix ships, then the postmortem sends the backfilled record and follow-ups through intake](images/scenario-incident.svg)

![Security advisory: security maintenance assesses exposure, and the routine upgrade goes through intake as a standard change with no ECR](images/scenario-security-advisory.svg)

Direct strategy, design, documentation and specialist requests can end at their own useful results. People and trusted automation can request the same activities. The host supplies triggers, tools, credentials, limits and action scope. Implementation and testing iterate, and a passing test does not establish a deployment or recovery.

## The phases

### 1. Planning

Use [intake](../plugins/sdlc/skills/intake/SKILL.md) when a request or ticket arrives: it decides whether the ticket is ready, needs clarification, needs a product decision, is deferred or is rejected, and assigns a risk tier.

Use [define](../plugins/sdlc/skills/define/SKILL.md) for a new product or large initiative: it agrees why the work is worth doing, its first useful scope, whether it is feasible and the order of milestones, and records them in the PRD. Use [plan](../plugins/sdlc/skills/plan/SKILL.md) for milestones: it defines each with entry and exit criteria in the [project plan](../plugins/sdlc/skills/artifacts/references/types/project-plan.md), answers "are we ready for this milestone?" and breaks a milestone into slices and tickets in the work-order shape. Product expertise supplies discovery and priority, engineering supplies feasibility, and delivery coordination helps when several changes or owners share prerequisites.

### 2. Requirements

Start with [analyze](../plugins/sdlc/skills/analyze/SKILL.md). For new systems, significant changes, rearchitecture or uncertain requirements, use [requirements-engineering](../plugins/sdlc/skills/requirements-engineering/SKILL.md) to elicit needs, define functional and measurable quality constraints, validate conflicts and link acceptance to evidence. Preserve accepted product intent. Requirements can be ready for solution design before implementation architecture is settled.

### 3. Design

Use [design](../plugins/sdlc/skills/design/SKILL.md) to settle a consequential choice before implementation. Start with [software types](../plugins/sdlc/skills/artifacts/references/software-types.md) to identify the affected components — frontend, backend, AI or library/CLI — and mark unaffected types explicitly. A software type belongs to a component, not to the project. A browser extension, REST API, multi-tenant backend or LangChain stack is a constraint on that type, not a new type.

For a consequential choice, produce at least three materially different options using the [option set](../plugins/sdlc/skills/design/references/option-set.md), and represent each for its type. Use wireframes or prototypes for UI. Use contracts, sequences, C4 views or a data model for services. Use context and evaluation plans for AI. Use public-surface and compatibility views for libraries. When types meet, decide the seam once — contract, error and denial mapping, pagination, authority, retry and compatibility — instead of duplicating it.

Record the decision in the [design proposal](../plugins/sdlc/skills/artifacts/references/types/design-proposal.md) as ECR §4, an RFC or a linked design record. Validate with [design validation](../plugins/sdlc/skills/design/references/design-validation.md) when uncertainty is material, and hand off through [design review](../plugins/sdlc/skills/design/references/design-review.md).

Design may run in parallel with requirements or implementation. A greenfield design can be entirely proposed with no implementation. Label assumed technology as assumed. A trivial local fix does not need a comprehensive design document.

### 4. Implementation

Break agreed work into bounded increments and choose verification for each. Use [implementation preparation](../plugins/sdlc/skills/system/references/implementation-preparation.md) when dependencies, migration, recovery or coordination warrant an explicit breakdown. Otherwise keep the breakdown in the ECR or the existing plan. Start with `implement` when the work is a defined ticket. For a milestone that still needs tickets, ask `plan` to break it down first. Use [git-contributions](../plugins/sdlc/skills/git-contributions/SKILL.md) for the objective worktree and matching frontend, backend, AI, database, native or platform expertise. Carry tests and affected documentation with the change.

### 5. Testing

Start with [test](../plugins/sdlc/skills/test/SKILL.md), with [testing-journey](../plugins/frontend-development/skills/testing-journey/SKILL.md), performance or resilience methods where relevant. Observe real behavior, repair failures and recheck without weakening acceptance. Code review is the `review` activity; documents are checked by the activity that owns them. See [engineering artifacts](artifact-workflow.md) for how verification evidence joins the change record.

### 6. Deployment

Start with [release](../plugins/sdlc/skills/release/SKILL.md). [CI/CD pipeline design](../plugins/development-tooling/skills/ci-cd-pipelines/SKILL.md) supports provider-neutral stages, artifacts, promotion, rollout and recovery. Remote actions need named authorization and a verified target. Under continuous deployment, the merge, tag or pipeline trigger is the release event: verify the rollout and served outcome rather than inventing a second manual action.

### 7. Maintenance

Maintenance has four complementary responsibilities: **respond and restore**, **reliability and signals**, **learn and prevent**, and **maintain and evolve**. They are not substeps of `improve`.

- Respond to incidents with [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md), recovery methods and [runbook reference](../plugins/sdlc/skills/artifacts/references/types/runbook.md), then learn through [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md).
- Manage [reliability](../plugins/sdlc/skills/software-architecture/references/reliability.md), [observability](../plugins/sdlc/skills/software-architecture/references/observability-and-monitoring.md), capacity, cost, vulnerabilities and credentials through the matching activities.
- Use `improve` and `run-dependency-maintenance` for evolution and upkeep.
- Feed operating evidence back into requirements, design and testing.

## Before and around the cycle

- **Product direction.** [product-direction](../plugins/sdlc/skills/product-direction/SKILL.md) owns user problems, priorities, useful scope and success signals. `business-strategy` owns viability and value capture, and `define-positioning` owns the positioning decision. These decisions inform planning and may be reopened by evidence.
- **Foundations.** `setup` uses [project-conventions](../plugins/sdlc/skills/project-conventions/SKILL.md) and relevant [CI/CD pipeline design](../plugins/development-tooling/skills/ci-cd-pipelines/SKILL.md). Establish foundations after enough product and architecture decisions exist for a new project. Maintain them as conditions change.
- **Feedback.** [run-product-feedback-analysis](../plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) evaluates existing user evidence and records a product-feedback analysis for product direction. Incident learning covers reliability and can also expose missing requirements or design protections.
- **Consequential findings.** Follow the [shared decision policy](../plugins/sdlc/skills/system/references/authority.md#consequential-findings) and continue independent authorized work. Do not invent acceptance or account permissions.

[Technical writing](../plugins/documentation/skills/technical-writing/SKILL.md) supplies cross-type writing craft and reader review. [Writing for agents](../plugins/documentation/skills/writing-for-agents/SKILL.md) supplies instruction structure for skills and agent-facing documents. The [software design description reference](../plugins/sdlc/skills/artifacts/references/types/sdd.md) explains structural, runtime, interface and deployment views with source evidence. The [`artifacts`](../plugins/sdlc/skills/artifacts/SKILL.md) skill owns artifact contracts, homes, quality and assurance. `software-architecture` owns architectural choices.

## Roles across the phases

These are typical contributions. In a small team, one person can cover several. Involve specialists when the change affects their decisions or evidence.

| Phase | Leads | Contributes | ECR contribution |
| --- | --- | --- | --- |
| Strategy | Founder or strategist, with the `strategy` plugin's activities | Product manager on product direction and customer evidence | None directly; link the strategy or positioning decision a change depends on |
| Planning | Product manager, or the change owner when the work is already defined | Architect on feasibility, engineer on cost, designer on the user problem, SRE on material operating risk | Outcome, scope, feasibility and next decision, with links to a brief, PRD or roadmap when useful |
| Requirements | Product manager and architect together: the product intent and the technical requirements are one decision | Engineer on feasibility and interfaces, QA on observable acceptance, designer on journeys, SRE on reliability requirements and SLOs, security engineer on security and privacy requirements | Agreed behavior, quality constraints and acceptance |
| Design | Architect and designer, each in their own concern | Engineer on implementability, QA on testability, SRE on operating and recovery implications, security engineer on threats and controls | Affected software types, materially different options, linked artifacts, seam and accepted decision |
| Implementation | Engineer | Architect on boundaries, designer on the affected surface, QA on test design, SRE on operability | Task breakdown, planned checks, actual changes and deviations |
| Testing | Engineer and QA | Product manager on outcomes, designer on the experience, architect on affected contracts, SRE on reliability paths, security engineer on security findings | Checked behavior, actual results and remaining gaps |
| Deployment | Engineer and SRE, executing within the project's release authorization | QA on smoke checks, architect on compatibility and rollback | Target, rollout or rollback evidence and observed result |
| Maintenance | SRE; security engineer for hardening and security maintenance | Engineer on defects and changes, QA on regressions, product manager on priorities from feedback | Operational learning and linked follow-up decisions |

Two leads in a phase means the decision is genuinely shared, not that both sign everything: requirements join product intent to technical constraints, testing joins implementation to deployment, deployment joins delivery to maintenance. A contributor supplies evidence or constraints for that phase's decision without owning it.

The founder or strategist owns business direction through the `strategy` plugin, before planning starts. The security engineer leads `software-security` work wherever it applies, along with the `harden` and `run-security-maintenance` activities. They also contribute to `run-compliance-assessment`.

![Roles against the strategy step and the seven phases: which role leads and which contributes in each](images/roles-lifecycle.svg)

## Coverage and limits

The skills describe ways of working across the lifecycle. Installing them does not establish application correctness, production readiness or compliance. Tooling, credentials, devices and platform-specific procedures must exist in the target environment. Package and discovery checks are recorded separately from application evidence in the [eval suite and evidence limits](../evals/README.md#recorded-evidence-and-limits).

Artifact types, planes, homes and handoffs are owned by the [`artifacts`](../plugins/sdlc/skills/artifacts/SKILL.md) skill. The practical guide is [Engineering artifacts and workspaces](artifact-workflow.md). Method and diagram detail lives with the owning skills, including [test](../plugins/sdlc/skills/test/SKILL.md), [testing-journey](../plugins/frontend-development/skills/testing-journey/SKILL.md), [performance](../plugins/development-tooling/skills/performance-testing/SKILL.md), [resilience](../plugins/sdlc/skills/testing-resilience/SKILL.md) and [observability](../plugins/sdlc/skills/software-architecture/references/observability-and-monitoring.md).
