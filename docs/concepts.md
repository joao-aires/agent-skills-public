# Conditor concepts

This page answers the design questions one at a time, each with a one-liner. [Usage](usage.md) shows the model at work, the [reference](reference.md) holds the lookup tables, and the [changelog](../CHANGELOG.md) records what changed between releases.

## What is Conditor?

Conditor is a methodology for coding agents, packaged as agent skills. It covers business strategy, product definition, delivery and operation. A person or a software factory asks for a piece of work. A skill does it within a stated scope, writes the result where the project keeps it, and stops at a defined point.

![Conditor in one picture: strategy, product, delivery and operations; the strategy and sdlc plugins; the core and stacks lines; and the activity, artifact and evidence spine](images/conditor-overview.svg)

<a id="the-core-plugins"></a>
A **plugin** is an install and update boundary, not an order of execution, and no plugin requires another:

| Line | Plugins | Job |
| --- | --- | --- |
| Core | `sdlc`, `strategy`, `documentation`, `visualization` and the stack-neutral discipline packs | The method: what to do, in what scope, with what evidence |
| Stacks | Frontend, backend, database, AI, language, tooling and platform packs | Expertise for a technology the project has chosen |

`sdlc` is the default install. `strategy` is a separate plugin because founders and delivery teams are different audiences. Core never names a stacks skill, so each line builds on its own. Each built plugin carries every file its skills need, including licenses and pinned, unedited upstream skills.

> One-liner: a request goes in, a stated outcome comes out, and the work stops where it said it would.

## Why activities, and what kinds of skill are there?

People ask for outcomes, such as "fix this defect", not for phases. So the unit of work is the **activity**: an engagement with an outcome, a stopping point and a handoff. Other skills support activities without starting work of their own.

| Kind | Owns | Examples |
| --- | --- | --- |
| `activity` | A requested engagement and where it stops | `intake`, `analyze`, `design`, `implement`, `fix`, `review` |
| `method` | Judgment that deepens an activity; the activity keeps the outcome | `software-architecture`, `requirements-engineering` |
| `workflow` | An ordered procedure, usually asked for by name | `git-contributions`, `grill-me`, `retro` |
| `system` | A shared model other skills read | `system`, `artifacts` |

Lookup material is a reference file inside a skill. Skills load in three layers: the description is always loaded and is what the agent selects on, the body loads when the skill runs, and a reference loads only when the body's reading trigger applies.

![A SKILL.md with authored and derived metadata, the four kinds with one color each, and the three loading layers](images/skill-anatomy.svg)

> One-liner: activities, not phases, are what people ask for, and descriptions are how the agent finds them.

## Why standard documents in known places?

Agents and people need one place to look for each fact, so Conditor uses the documents engineering standards already name:

- **Standing documents describe the product:** PRD, SRS, SDD, API specification, security and privacy design, test plan, UX/UI design spec, ADRs, project plan and developer guide. There are no topic documents: a permission model becomes a section of one of these.
- **Change records describe one change.** The engineering change record (ECR) points at requirement IDs and design sections instead of copying them. Pull requests and issues are views of it.
- **Homes are attributes.** `setup` writes the project's artifact home map, and `artifacts` resolves it.
- **Evidence is stated as observed.** A check that did not run is reported as not run.

![Every artifact type grouped by plane, with the activities that write each plane's types](images/artifacts-planes.svg)

> One-liner: standing documents describe the product; change records describe one change.

## What is a work type, and why does it pick the route?

A bug and a new product need different amounts of work. The **work type** (epic, feature, improvement, bug, standard change, spike, emergency fix or incident) selects the **route**: which activities run, at what depth, and which documents they create or update.

```text
request → intake: work type, mode, risk tier → route → activities → create or update documents
        → release → operation produces signals → new requests
```

`intake` is the single front door and returns the route. A route runs a phase fully, checks it lightly, or skips it. The **mode** decides whether the work writes new standing documents (build) or edits them in place in the same pull request as the code (change). The **risk tier**, R0 to R3, sets how much review and evidence the later stages need.

![The seven phases as a ring around intake, with each work type as a colored ring of full and light stops and dashed returns to planning](images/work-type-cycle.svg)

Maintenance activities notice problems and raise work, and delivery activities carry it out. `run-quality-review` and `run-security-review` stop at work items, which `intake` routes as improvements to `implement`. `fix` builds bugs and emergency fixes. Strategy runs its own cycle (understand, choose, commit, review) and sends each accepted bet to `intake` as an epic.

![The strategy cycle: understand, choose, commit and review, with review reopening understand and choose, and commit handing accepted bets to product definition in the SDLC](images/strategy-cycle.svg)

The [work-types reference](../plugins/sdlc/skills/system/references/work-types.md) owns the routes, depths, records and the standards they follow. They are data in [`work-types.json`](../plugins/sdlc/skills/system/references/work-types.json), checked by `python scripts/work_types.py --check`.

> One-liner: the work type picks the route; the mode and risk tier set the depth.

## What starts maintenance work?

A signal from operation, users, suppliers or the business. The activity that processes it raises a work item at `intake`.

<!-- BEGIN GENERATED: work-type-signals -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Signal | Examples | Processed by | Becomes | Basis |
| --- | --- | --- | --- | --- |
| Operational events | alerts, SLO burn, error spikes, outages | `run-incident-response` | Incident; then an emergency fix, bug or improvement | ITIL event and incident management |
| User-reported problems | support tickets, bug reports | `intake` | Bug, or an incident when the service is down | ITIL incident management; ISO/IEC 14764 problem report |
| Recurring causes | repeat incidents, postmortem findings, operations review trends | `run-postmortem`, `run-operations-review` | Bug or improvement | ITIL problem management |
| Security and dependency advisories | CVE alerts, scanner findings, end-of-life notices | `run-security-maintenance`, `run-dependency-maintenance` | Standard change; an emergency fix when exploited | ISO/IEC 14764 adaptive and preventive change; ISO/IEC 27001 vulnerability management |
| Product signals | analytics, experiments, engagement, customer feedback and interviews | `run-product-feedback-analysis` | Improvement, feature or epic; or input to strategy | ISO/IEC 14764 perfective change; ITIL continual improvement |
| External obligations | regulation, audits, contracts, platform changes | `run-compliance-assessment` | Feature, improvement or standard change | ISO/IEC 14764 adaptive change |
| Internal quality | technical debt, slow or fragile areas, performance and resilience reviews | `run-quality-review` | Improvement; a bug when behavior violates a requirement | ISO/IEC 14764 perfective and preventive change; ISO/IEC 25010 quality characteristics |
| Internal security weaknesses | security concerns about existing code, review and scanner findings in the code | `run-security-review` | Improvement; an emergency fix when exploited | ISO/IEC 14764 preventive change; ISO/IEC 27001 technical vulnerability management |
| Business direction | strategy, roadmap bets, new products | Business strategy work; accepted bets arrive at intake | Epic | ISO/IEC/IEEE 15288 business or mission analysis |

<!-- END GENERATED: work-type-signals -->

> One-liner: maintenance starts from a signal, and every signal enters through intake.

## Why stopping points, and why ask before moving on?

An agent that keeps going past its brief makes decisions nobody asked for. So each activity stops at a stated point: `design` at a decision with no code, `implement` at a pushed change with green checks. When it stops, it shows what it wrote and where, and asks whether to continue to the named next activity. The implement, test and review loop asks once, when the change is verified.

Work is not one pipeline. Requirements, design and implementation can each be at a different point, with one focus at a time, and evidence can reopen an earlier decision. The [engagement state](../plugins/sdlc/skills/system/references/engagement-state.md) records the focus, open threads and reopens, so a new session resumes where the work stands.

![Parallel requirements, design, implementation, testing and operations threads with one focus and reopen paths](images/lifecycle-threads.svg)

Authority is separate from the activity: commit, push, merge, deploy and contact each need their own grant, and installing a skill grants none. [Transitions](../plugins/sdlc/skills/system/references/transitions.md#ask-before-moving-on) and [authority](../plugins/sdlc/skills/system/references/authority.md) own the rules.

> One-liner: each activity stops at a stated point and asks before the next one starts.

<a id="connections"></a>
## How do skills find each other?

The agent **routes** to a skill from its description, or a person names it. An activity **composes** a method or outside expertise and keeps its own outcome, and **hands off** to the next activity at a phase boundary.

Inside a plugin, a skill links another directly. Across plugins, it names the kind of expertise it needs in a `## Composition` section, and the agent picks a match from the installed skills. Without one, the agent uses project evidence and primary sources and keeps the same acceptance. The [composition reference](../plugins/sdlc/skills/system/references/composition.md) holds the rules.

![Route, compose and hand off; an activity reaching other plugins through the six connection types; and the fallback when nothing is installed](images/capabilities-connect.svg)

> One-liner: missing guidance never lowers the bar; it only changes where the evidence comes from.

## How does Conditor fit a software factory?

A software factory is a setup where agents pick up queued work and return changes for people to approve. Conditor does not run agents or enforce controls. It defines the records that travel with the work, the JSON Schema [ports](../plugins/sdlc/skills/system/references/ports/README.md): work order, return record, evidence block, decision request, outcomes and risk tiers. The host enforces: queue leases, isolated workspaces, scoped credentials, an independent reviewer and approval pinned to the commit. A missing capability changes the evidence, not the standard.

![One ticket in eight numbered steps across three lanes: your product team, Conditor and your factory software, with the ports they exchange](images/factory-fit.svg)

The [reference](reference.md#software-factory) lists who owns each job, the transports and the claims to verify rather than trust.

> One-liner: Conditor says what must be true; the host makes it hard to skip.

## Who does what?

Roles map onto phases. A product manager and an architect lead requirements together, an engineer and QA lead testing, and an SRE leads maintenance, with a security engineer for security reviews and security maintenance. In a small team, one person covers several roles. The [roles table](reference.md#roles-across-the-phases) has the detail.

![Roles against the strategy step and the seven phases: which role leads and which contributes in each](images/roles-lifecycle.svg)

> One-liner: a lead owns the phase's decision; a contributor brings evidence to it.

## What do the checks prove?

Repository checks confirm structure: manifests, metadata, links, packaging and generated tables. They do not prove that an agent picks the right skill or builds a working application. The [evaluation suite](../evals/README.md) measures behavior on fixture-scale work and records its limits. The [maintainer guide](maintainer-reference.md) covers extending the collection.

> One-liner: a passing check describes its revision, not the application.
