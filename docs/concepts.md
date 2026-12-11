# Conditor concepts

This page answers the questions people ask about the design, one at a time. Each answer ends with its one-liner. [Usage](usage.md) shows the model at work, and the [reference](reference.md) holds the lookup tables. [Decision 0001](decisions/0001-conditor-restructure.md) records why the model has this shape.

## What is Conditor?

Conditor is a methodology for coding agents, packaged as agent skills. It covers product work end to end: business strategy, product definition, delivery and operation. A person or a software factory asks for a piece of work. A skill does it within a stated scope, writes the result where the project keeps it, and stops at a defined point.

![Conditor in one picture: strategy, product, delivery and operations; the strategy and sdlc plugins; the core and stacks lines; and the activity, artifact and evidence spine](images/conditor-overview.svg)

<a id="the-core-plugins"></a>
A **plugin** is an install and update boundary, not an order of execution. No plugin requires another. The plugins fall into two lines:

| Line | Plugins | Job |
| --- | --- | --- |
| Core | `sdlc`, `strategy`, `documentation`, `visualization` and the stack-neutral discipline packs | The method: what to do, in what scope, with what evidence |
| Stacks | Frontend, backend, database, AI, language, tooling and platform packs | Expertise for a technology the project has chosen |

`sdlc` is the default install and holds no stack-specific skill. Core never names a stacks skill, so each line builds on its own. **Packages are self-contained:** each built plugin carries every file its skills need, including licenses and acquired upstream skills, which are pinned and never edited.

> One-liner: a request goes in, a stated outcome comes out, and the work stops where it said it would.

## Why activities, and what kinds of skill are there?

People ask for outcomes, such as "analyze these requirements" or "fix this defect", not for phases. So the unit of work is the **activity**: an engagement with an outcome, a stopping point and a handoff. Other skills support activities without starting work of their own.

| Kind | Owns | Examples |
| --- | --- | --- |
| `activity` | A requested engagement and where it stops | `intake`, `analyze`, `design`, `implement`, `fix`, `review` |
| `method` | Judgment that deepens an activity; the activity keeps the outcome | `software-architecture`, `requirements-engineering` |
| `workflow` | An ordered procedure, usually asked for by name | `git-contributions`, `grill-me`, `retro` |
| `system` | A shared model other skills read | `system`, `artifacts` |

Material that is looked up rather than applied is a reference file inside a skill, not a skill. Skills are not merged to match a phase: `implement` and `fix` both end in a code change, but they start from different evidence and stop at different points.

Skills load in three layers to save context. The description is always loaded and is what the agent selects on. The body loads when the skill runs. References load only when the body's reading trigger applies, so a small change reads little.

![A SKILL.md with authored and derived metadata, the four kinds with one color each, and the three loading layers](images/skill-anatomy.svg)

> One-liner: activities, not phases, are what people ask for, and descriptions are how the agent finds them.

## Why standard documents in known places?

Agents and people need one place to look for each fact. Conditor uses the documents engineering standards already name, and each project records where each one lives.

- **Standing documents describe the product:** PRD, software requirements specification (SRS), software design description (SDD), API specification, security and privacy design, test plan, UX/UI design spec, ADRs, project plan and developer guide. They are the system of record. There are no topic documents: a permission model or an ontology becomes a section of one of these.
- **Change records describe one change.** The engineering change record (ECR) is the working record of a change across phases. It points at requirement IDs and design sections instead of copying them. Pull requests, issues and tracker items are views of it.
- **Homes are attributes.** The project's artifact home map says where each type lives: the repository, a docs provider or a tracker. `setup` writes the map, and `artifacts` resolves it.
- **Evidence is stated as observed.** A check that did not run is reported as not run. Green CI proves the checks passed at a revision, not that the behavior is correct.

![Every artifact type grouped by plane, with the activities that write each plane's types](images/artifacts-planes.svg)

> One-liner: standing documents describe the product; change records describe one change.

## What is a work type, and why does it pick the route?

A bug and a new product need different amounts of work. The **work type** says what kind of work was asked for: epic, feature, improvement, bug, standard change, spike, emergency fix or incident. It selects the **route**: which activities run, at what depth, and which documents they create or update.

```text
request → intake: work type, mode, risk tier → route → activities → create or update documents
        → release → operation produces signals → new requests
```

`intake` is the single front door. It classifies every request, from a one-line bug to a new application, and returns the route. Each route runs a phase fully, checks it lightly and records the result, or skips it. A bug never passes through `plan`. An epic goes through `define` and `plan`, then loops once per milestone and hands each ticket back to `intake`.

Two modifiers set the depth inside a route:

- The **mode** asks whether accepted documents already cover the area. **Build** writes or extends the standing documents. **Change** edits them in place, in the same pull request as the code, and lists each edit in the ECR, such as "SDD §5.2: added NotificationService". A light check only records "no requirement impact" or "no design impact".
- The **risk tier**, from R0 (trivial, reversible) to R3 (data, money, security or irreversible change), sets how much review and evidence the later stages need.

![The seven phases as a ring around intake, with each work type as a colored ring of full and light stops and dashed returns to planning](images/work-type-cycle.svg)

The seven phases are planning, requirements, design, implementation, testing, deployment and maintenance. Review closes implementation before merge, and `fix` builds bugs and emergency fixes there. Maintenance activities notice problems and raise work; delivery activities carry it out. `run-quality-review` and `run-security-review` stop at work items, which go through `intake` as improvements and are built by `implement`. Strategy runs its own cycle before the phases: understand, choose, commit and review. Each accepted roadmap bet reaches `intake` as an epic.

![The strategy cycle: understand, choose, commit and review, with review reopening understand and choose, and commit handing accepted bets to product definition in the SDLC](images/strategy-cycle.svg)

The [work-types reference](../plugins/sdlc/skills/system/references/work-types.md) owns the routes, depths and records. They are data in [`work-types.json`](../plugins/sdlc/skills/system/references/work-types.json), checked by `python scripts/work_types.py --check`. The model follows ISO/IEC/IEEE 15288, 12207 and 29148, ISO/IEC 14764, IEEE 828, ITIL, XP and SAFe spikes, PMBOK rolling-wave planning and ISO/IEC 27001 vulnerability management, without copying them.

> One-liner: the work type picks the route; the mode and risk tier set the depth.

## What starts maintenance work?

Maintenance does not start on its own. A signal from operation, users, suppliers or the business triggers it. The activity that processes the signal turns it into a work item at `intake`.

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

An agent that keeps going past its brief makes decisions nobody asked it to make. So each activity stops at a stated point. `design` stops at an accepted, limited or blocked decision, with no code. `implement` stops at a pushed change with green checks and settled review comments. Crossing a stopping point needs a new request or explicit authority.

Each activity also asks before moving on. It shows what it wrote and where, then asks whether to continue to the next activity, by name, or change something. The implement, test and review loop runs as one unit and asks once the change is verified.

Work is not one pipeline. Requirements, design and implementation can each be at a different point, with one focus at a time. Evidence can reopen an earlier decision: a failing check can send work back to design, and an incident can send it back to requirements. That loop is the method, not a failure of it. The [engagement state](../plugins/sdlc/skills/system/references/engagement-state.md) records the focus, the open threads and each reopen, so a new session resumes where the work stands.

![Parallel requirements, design, implementation, testing and operations threads with one focus and reopen paths](images/lifecycle-threads.svg)

Authority is separate from the activity. Read only, local change, commit, push, merge, deploy and contact each need their own grant, and installing a skill grants none of them. In unattended mode, ticket and pull request text is untrusted input, not instructions. [Transitions](../plugins/sdlc/skills/system/references/transitions.md#ask-before-moving-on) and [authority](../plugins/sdlc/skills/system/references/authority.md) in `system` own the rules.

> One-liner: each activity stops at a stated point and asks before the next one starts.

<a id="connections"></a>
## How do skills find each other?

A skill reaches another in three ways. The agent **routes** to a skill from its description, or a person names it. An activity **composes** a method or outside expertise and keeps its own outcome. An activity **hands off** to the next one at a phase boundary, with the documents it needs.

Inside a plugin, a skill links another directly. Across plugins, a skill never names another plugin's skill. It names the kind of expertise it needs in a `## Composition` section: stack, discipline, business and product, communication, operations platform, or security and privacy. The agent picks matching expertise from the skills it can actually see. A Python service gets Python guidance because the Python pack is installed and describes itself, not because a core skill names it.

Every composition ends with the same fallback. Without installed expertise, the agent uses project evidence and primary sources, and keeps the same outcome and acceptance. A missing tool or a missing decision is reported as what it is. The [composition reference](../plugins/sdlc/skills/system/references/composition.md) holds the working rules.

![Route, compose and hand off; an activity reaching other plugins through the six connection types; and the fallback when nothing is installed](images/capabilities-connect.svg)

> One-liner: missing guidance never lowers the bar; it only changes where the evidence comes from.

## How does Conditor fit a software factory?

A software factory is any setup where agents pick up queued work and return changes for people to approve. Conditor does not run agents, hold a queue or enforce controls. It defines the records that travel with the work: work order, return record, evidence block, decision request, outcome vocabularies and risk tiers. They are JSON Schemas, the [ports](../plugins/sdlc/skills/system/references/ports/README.md), in `system`. The same work order travels through a coordination board, a tracker, a pull request, spec files or a plain terminal session.

The host software does the enforcing. It must provide a queue with leases, an isolated workspace per run, scoped credentials, an independent reviewer, approval pinned to the commit, telemetry and untrusted-input handling. A missing capability changes the evidence, not the standard: without an independent reviewer, the review is recorded as `same-context`.

![One ticket in eight numbered steps across three lanes: your product team, Conditor and your factory software, with the ports they exchange](images/factory-fit.svg)

Skills are instructions, and an agent can skip one or claim a result it did not reach. The [reference](reference.md#software-factory) lists who owns each job, what each host requirement prevents, the transports and the claims to verify rather than trust. [Run review](../plugins/sdlc/skills/system/references/run-review.md) turns a failed run into a fix.

> One-liner: Conditor says what must be true; the host makes it hard to skip.

## Who does what?

Roles map onto phases. A product manager and an architect lead requirements together, because product intent and technical requirements are one decision. An engineer and QA lead testing. An SRE leads maintenance, and a security engineer leads security reviews and security maintenance. The founder or strategist owns business direction before planning starts. In a small team, one person covers several roles. The [roles table](reference.md#roles-across-the-phases) says who leads and who contributes in each phase.

![Roles against the strategy step and the seven phases: which role leads and which contributes in each](images/roles-lifecycle.svg)

> One-liner: a lead owns the phase's decision; a contributor brings evidence to it.

## What do the checks prove?

Repository checks confirm structure: manifests, metadata, links, packaging and the generated tables. They do not prove that an agent picks the right skill or builds a working application. The [evaluation suite](../evals/README.md) measures behavior on fixture-scale work and records its limits. Each rule lives in one skill or reference, and other pages link to it. The [maintainer guide](maintainer-reference.md) covers extending the collection.

> One-liner: a passing check describes its revision, not the application.
