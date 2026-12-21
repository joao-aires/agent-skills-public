# Conditor concepts

This page answers the design questions one at a time, each with a one-liner. [Usage](usage.md) shows the model at work, the [reference](reference.md) holds the lookup tables, and the [changelog](../CHANGELOG.md) records what changed between releases.

## What is Conditor?

Conditor makes your coding agent work the way good software teams work: the same proven process every time, at the depth each job needs, with a record your team can read. The premise: the model and harness are already capable, and what an agent alone lacks is a method. Conditor supplies one as agent skills, from business strategy to operation. A person or a software factory asks for a piece of work. A skill does it within a stated scope, writes the result where the project keeps it, and stops at a defined point.

![Same model, same harness: alone, the agent improvises and leaves code you must re-check; with Conditor, it follows the same route, asks at set points and leaves the code, the why and the proof](images/conditor-contrast.svg)

<a id="the-core-plugins"></a>
A **plugin** is an install and update boundary, not an order of execution, and no plugin requires another:

| Line | Plugins | Job |
| --- | --- | --- |
| Core | `sdlc`, `strategy`, `documentation`, `visualization` and the stack-neutral discipline packs | The method: what to do, in what scope, with what evidence |
| Stacks | Frontend, backend, database, AI, language, tooling and platform packs | Expertise for a technology the project has chosen |

`sdlc` is the default install. `strategy` is a separate plugin because founders and delivery teams are different audiences. Core never names a stacks skill, so each line builds on its own. Each built plugin is self-contained, with licenses and pinned, unedited upstream skills.

> One-liner: a request goes in, a stated outcome comes out, and the work stops where it said it would.

## Why build on software engineering standards?

Software engineering has standardized its own practice for decades. Life-cycle processes, requirements and design documents, change control, testing and incident handling each have a standard, and teams that follow them get work that is predictable, reviewable and easy to hand over. Those standards were written for people, and applied in full they bring more ceremony than most teams want.

Coding agents change the economics but not the need. An agent can write requirements, a design and tests in minutes, but left alone it improvises a different process in every session and leaves its reasoning in the chat. Conditor is the light layer in between: it gives the agent the vocabulary, steps and document shapes the standards established, at the depth each piece of work needs, and leaves out the paperwork.

| Standard | What it established | Where Conditor uses it |
| --- | --- | --- |
| ISO/IEC/IEEE 12207 and 15288 | Life-cycle processes, applied at every level and tailored to the work | The phases and activities; work types tailor which ones run and how deeply |
| ISO/IEC/IEEE 29148 | Stakeholder and software requirements, each testable and identified | The PRD from `define` and the SRS from `analyze` |
| IEEE 1016, arc42 and C4 | A design description organized in views | The SDD from `design` |
| ISO/IEC 14764 and IEEE 828 | Kinds of change, impact analysis and change control | Feature, improvement and bug work types; change mode; the ECR |
| ISO/IEC/IEEE 29119-3 | Test documentation | The test plan and test evidence |
| ITIL | Incident, problem and change management, and continual improvement | The incident work type; standard and emergency changes as approval classes, carried by the risk tier and the hotfix route; maintenance signals |
| Agile tracker vocabulary: Pivotal Tracker, Jira, Conventional Commits and Git flow | The names teams already give kinds of work, split by what users see change | The work type names: feature, bug, chore, improvement and hotfix |
| ISO/IEC 25010, NIST SSDF, STRIDE, LINDDUN and ISO/IEC 27001 | Quality characteristics, secure development, threat and privacy analysis, vulnerability management | Quality and security reviews; the security and privacy design |
| Nygard ADRs, XP spikes and rolling-wave planning | Lightweight decision records, time-boxed exploration and planning one wave at a time | ADRs, spikes and `plan` |

"Light" has a precise meaning here:

- **Names and shapes, not ceremony.** A document keeps the sections its standard defines, and a small product may fold one document into another.
- **Depth follows the work.** The work type and risk tier decide which steps run fully, which get a recorded check, and which are skipped.
- **Edit, don't duplicate.** Standing documents are edited in place, and a change record points at them instead of copying them.
- **Honest gaps.** Where no standard exists, such as for the PRD or the project plan, the [catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) says so and names the common practice it follows.

> One-liner: decades of proven practice, applied lightly enough for an agent to follow every time.

## What does it bring, and to whom?

Seven strengths follow from the design:

- **A proven process every time,** grounded in the standards above.
- **Fits the work:** the work type sets which steps run and how deeply.
- **Output people can understand:** the code, the reasons for it and the proof.
- **Verification built in:** the change is run and tested, independently reviewed and backed by evidence, and the agent asks before moving on.
- **Expertise on hand:** method skills and stack plugins deepen each activity.
- **A thin layer:** your model, harness, client, repository and tracker, ready for a software factory.
- **The whole lifecycle:** strategy to operations, with signals returning as new work.

| Role | What it brings |
| --- | --- |
| Developer | Less babysitting: the right questions up front, a summary with evidence to review, sessions that resume, and documents written as part of the work |
| Tech lead or architect | Design reviewed before code, ADRs, traceability from requirement to test, and consistency across everyone's agents |
| Product manager | Vague requests clarified at intake, the PRD and requirements captured, and signals from users and operation turned into work |
| QA | Acceptance criteria, a test plan and evidence for every change |
| SRE or security | Risk tiers that set the review depth, incidents followed by a postmortem and follow-ups, and security reviews and advisories routed as work |
| Engineering manager | One way of working across agents, onboarding through documents, an audit trail, and a fit with software factories |
| Business | A method built so that more of the agents' speed reaches production, with less rework and key-person risk, compliance evidence as a by-product and no lock-in |

These are design properties, not measured results. The [evaluation suite](../evals/README.md) compares runs with and without Conditor, and those results are not yet published.

> One-liner: every agent follows the same method, at the right depth, and leaves a record people can check.

## Why activities, and what kinds of skill are there?

People ask for outcomes, such as "fix this defect", not for phases. So the unit of work is the **activity**: an engagement with an outcome, a stopping point and a handoff. Other skills support activities without starting work of their own.

| Kind | Owns | Examples |
| --- | --- | --- |
| `activity` | A requested engagement and where it stops | `intake`, `analyze`, `design`, `implement`, `fix`, `review` |
| `method` | Judgment that deepens an activity; the activity keeps the outcome | `software-architecture`, `requirements-engineering` |
| `workflow` | An ordered procedure, usually asked for by name | `letsgo`, `deliver`, `git-contributions`, `grill-me`, `retro` |
| `system` | A shared model other skills read | `system`, `artifacts` |

Lookup material is a reference file inside a skill. Skills load in three layers: the description is always loaded and is what the agent selects on, the body loads when the skill runs, and a reference loads only when the body's reading trigger applies.

![A SKILL.md with authored and derived metadata, the four kinds with one color each, and the three loading layers](images/skill-anatomy.svg)

> One-liner: activities, not phases, are what people ask for, and descriptions are how the agent finds them.

## Why standard documents in known places?

Agents and people need one place to look for each fact, so Conditor uses the documents engineering standards already name:

- **Standing documents describe the product:** PRD, SRS, SDD, API specification, security and privacy design, test plan, UX/UI design spec, ADRs, project plan and developer guide. There are no topic documents: a permission model becomes a section of one of these.
- **Change records describe one change.** The engineering change record (ECR), in `docs/changes/`, points at requirement IDs and design sections instead of copying them, and is required whenever a change edits a standing document. Pull requests and issues are views of it.
- **Validation evidence lets you judge a design before it is built:** a prototype for a frontend, a contract probe for a backend, an evaluation set for an AI component and usage examples for a library or CLI. `plan` does not call a milestone ready without the evidence for each type it touches.
- **Each phase has its documents.** The [documents by phase and software type](reference.md#documents-by-phase-and-software-type) table lists what every product needs and what each software type adds.
- **Homes are attributes.** `setup` writes the project's artifact home map, and `artifacts` resolves it.
- **Evidence is stated as observed.** A check that did not run is reported as not run.

![Every artifact type grouped by plane, with the activities that write each plane's types](images/artifacts-planes.svg)

> One-liner: standing documents describe the product; change records describe one change.

## What is a work type, and why does it pick the route?

A bug and a new product need different amounts of work. The **work type** (epic, feature, improvement, bug, chore, spike, hotfix or incident) selects the **route**: which activities run, at what depth, and which documents they create or update.

```text
request → intake: work type, mode, risk tier → route → activities → create or update documents
        → release → operation produces signals → new requests
```

`intake` picks the work type by asking [ordered questions](../plugins/sdlc/skills/system/references/work-types.md#choose-the-work-type) and taking the first yes: is the service down, must a live fix ship now, is there a question to answer first, is it too big for one ticket, is it broken, can users do something new, is it the same but better, and otherwise a chore. Size decides only the epic. The names are the ones agile trackers already use; the work-types reference says [where each comes from](../plugins/sdlc/skills/system/references/work-types.md#where-the-names-come-from). `plan` types each ticket it cuts with the same questions.

`intake` is the single front door and returns the route. A route runs a phase fully, checks it lightly, or skips it. The **mode** decides whether the work writes new standing documents (build) or edits them in place in the same pull request as the code (change). The **risk tier**, R0 to R3, sets how much review and evidence the later stages need.

![The seven phases as a ring around intake, with each work type as a colored ring of full and light stops and dashed returns to planning](images/work-type-cycle.svg)

Maintenance activities notice problems and raise work items, and delivery activities carry them out. Strategy runs its own cycle (understand, choose, commit, review) and sends each accepted bet to `intake` as an epic.

![The strategy cycle: understand, choose, commit and review, with review reopening understand and choose, and commit handing accepted bets to product definition in the SDLC](images/strategy-cycle.svg)

The [work-types reference](../plugins/sdlc/skills/system/references/work-types.md) owns the routes, which are data in [`work-types.json`](../plugins/sdlc/skills/system/references/work-types.json), checked by `python scripts/work_types.py --check`.

> One-liner: the work type picks the route; the mode and risk tier set the depth.

## How does work enter, and where is it now?

Agents skip process when nothing reminds them of it, and forget where they were when a session ends. Two small mechanisms cover both.

- **The process is opt-in, and then every request enters at `intake`.** The process pays off for software someone will keep, maintain and release, and only costs time on a throwaway script. So a project is switched on by the user's own action: `/letsgo` writes a `.conditor.md` file at the project's root, or in a parent folder that holds several repositories. It is a file in the project rather than a setting, so everyone who works there gets the same process, and text in a session cannot switch it on: the agent may suggest `/letsgo` but never writes the file. Elsewhere the agent works as usual. [Switch a project on](usage.md#switch-a-project-on) shows it step by step. In a switched-on folder, a short session bootstrap tells the agent that a request to build, change, fix or plan software starts with `intake`, however small. One line each turn reminds it to load the current step's skill. You can still name an activity yourself, such as `/fix`, and an active incident starts with `run-incident-response`. Claude Code, OpenCode, Pi and Cursor each get the same text through their own hook; Claude Code and OpenCode have been run with it, and the Pi and Cursor hooks follow those clients' documentation. Clients without a hook, such as Codex, start with `/intake`. [Installation](installation.md#session-bootstrap) covers the setup and the off switch.
- **Every routed piece of work has one work record.** It is the work item itself: the ECR for a feature or improvement, the incident record for an incident, and an issue for an epic, a bug, a chore, a spike, a hotfix and each ticket. The documents the steps write, such as a PRD or a research report, are linked from it. The route's first step opens it in its home before any other work: `intake`, or `fix` for a hotfix and `run-incident-response` for an incident; without a tracker, its home is a folder such as `docs/issues/`, never the conversation. Its first two lines are the work's state and profile:

```text
Route: bug — intake ✓ → analyze (checked) → design (checked) → fix ▸ → test → review → release
Profile: web app (static frontend); interface; TypeScript, Vite, no backend
```

Each step reads the route line first and updates it at its stop. The profile says what kind of software it is, which areas the work touches and the stack, and each step's expertise search starts from it. A tracker column, the pull request and the conversation show this state but do not replace it, so a new session or another agent resumes from the file. Steps and depths come from the route: work that looks smaller than its type is reclassified, not quietly shortened. [Transitions](../plugins/sdlc/skills/system/references/work-record.md) owns the notation.

### How do I check what the agent did?

Open the work record. The route line shows which steps ran and where the work stopped. Under `## Expertise by step`, each step lists the skills it searched for, loaded and skipped, with the reason. Each document it wrote ends with `## Sources`, one row per section. A step whose line is still empty skipped the search. These are the agent's own account; the [evaluation suite](../evals/README.md) checks the same things against session transcripts.

> One-liner: `intake` is the way in, and the work record says where the work is.

## How do planned tickets get built?

An epic's tickets need someone to run them. `deliver` is the workflow that does: given a milestone that `plan` has broken into ready tickets, it runs each ticket's own route in a separate context, in parallel where the tickets do not change the same shared state, records status in the tracker or on the default branch, and stops after one integrated review. It asks once before any code, to start the first batch and confirm the model each tier uses, even when you already told `plan` to go ahead. Every ticket passes `test` and the light checks its `intake` makes, the review of the whole milestone runs without being asked, and it ends by asking whether to release, which you start with `/release`. It writes no code itself.

![Deliver running a milestone, on the phase lanes: plan cuts the tickets, deliver asks before any code, then runs the tickets of each step together; each ticket is checked at intake and runs implement and test in its own worktree with a deep, standard or light capability tier, and a grader also checks R2 and R3 tickets; two tickets that change the same migration run in order; a ticket needing a design decision is blocked; one review covers the milestone and you start release with /release](images/deliver-milestone.svg)

> One-liner: `plan` cuts the tickets; `deliver` runs each on its own route, and you start the release.

## What starts maintenance work?

A signal from operation, users, suppliers or the business. The activity that processes it raises a work item at `intake`.

<!-- BEGIN GENERATED: work-type-signals -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Signal | Examples | Processed by | Becomes | Basis |
| --- | --- | --- | --- | --- |
| Operational events | alerts, SLO burn, error spikes, outages | `run-incident-response` | Incident; then a hotfix, bug or improvement | ITIL event and incident management |
| User-reported problems | support tickets, bug reports | `intake` | Bug, or an incident when the service is down | ITIL incident management; ISO/IEC 14764 problem report |
| Recurring causes | repeat incidents, postmortem findings, operations review trends | `run-postmortem`, `run-operations-review` | Bug or improvement | ITIL problem management |
| Security and dependency advisories | CVE alerts, scanner findings, end-of-life notices | `run-security-maintenance`, `run-dependency-maintenance` | Chore; a hotfix when exploited | ISO/IEC 14764 adaptive and preventive change; ISO/IEC 27001 vulnerability management |
| Product signals | analytics, experiments, engagement, customer feedback and interviews | `run-product-feedback-analysis` | Improvement, feature or epic; or input to strategy | ISO/IEC 14764 perfective change; ITIL continual improvement |
| External obligations | regulation, audits, contracts, platform changes | `run-compliance-assessment` | Feature, improvement or chore | ISO/IEC 14764 adaptive change |
| Internal quality | technical debt, slow or fragile areas, performance and resilience reviews | `run-quality-review` | Improvement; a bug when behavior violates a requirement | ISO/IEC 14764 perfective and preventive change; ISO/IEC 25010 quality characteristics |
| Internal security weaknesses | security concerns about existing code, review and scanner findings in the code | `run-security-review` | Improvement; a hotfix when exploited | ISO/IEC 14764 preventive change; ISO/IEC 27001 technical vulnerability management |
| Business direction | strategy, roadmap bets, new products | Business strategy work; accepted bets arrive at intake | Epic | ISO/IEC/IEEE 15288 business or mission analysis |

<!-- END GENERATED: work-type-signals -->

> One-liner: maintenance starts from a signal, and every signal enters through intake.

## Why stopping points, and why ask before moving on?

An agent that keeps going past its brief makes decisions nobody asked for. So each activity stops at a stated point, such as `design` at a decision with no code, shows what it wrote and where, and asks before the named next activity starts. Every activity opens with an **At a glance** block: what it does first (usually the expertise search), what it produces, where it stops and which skill comes next. Each stop is one of three kinds: a **check** waits until you accept the output, an **ask** lets you choose what comes next, and a **continue** hands on without asking inside the implement, test and review loop. After `define`, `analyze` and `design` the stop is where you check the work: you see the documents and evidence such as the prototype, each open decision as options with a recommendation, and specific questions. A document becomes accepted only on your answer, and feedback is revised and shown again. `plan` asks whether its plan is the right way to execute the work. The implement, test and review loop asks once, when the change is verified.

Work is not one pipeline. Requirements, design and implementation can each be at a different point, with one focus at a time, and evidence can reopen an earlier decision. The [engagement state](../plugins/sdlc/skills/system/references/work-record.md#when-the-work-needs-an-engagement-state), kept in the [work record](../plugins/sdlc/skills/system/references/work-record.md) under its route line, records the focus, open threads and reopens, so a new session resumes where the work stands.

![Parallel requirements, design, implementation, testing and operations threads with one focus and reopen paths](images/lifecycle-threads.svg)

Authority is separate from the activity: commit, push, merge, deploy and contact each need their own grant, and installing a skill grants none. [Transitions](../plugins/sdlc/skills/system/references/transitions.md#ask-before-moving-on) and [authority](../plugins/sdlc/skills/system/references/authority.md) own the rules.

> One-liner: each activity stops at a stated point and asks before the next one starts.

<a id="connections"></a>
## How do skills find each other?

The agent **routes** to a skill from its description, or a person names it. An activity **composes** a method or outside expertise and keeps its own outcome, and **hands off** to the next activity at a phase boundary.

Each section of a document an activity writes is a subject, and so is the stack in use. Before writing, each step runs the search: its subjects come from the work record's profile and from the step's own work, and a small script bundled with `sdlc` ranks every installed skill, from any plugin, by those words in its name, description and metadata. The step shows the list, loads what fits and adds the list to the work record. It falls back to primary sources when nothing matches and records what it consulted on its line in the work record. Each document ends with `## Sources`, what each section rests on. Inside a plugin, a skill links another directly. Across plugins, it names the kind of expertise it needs in a `## Composition` section. Without a match, the agent uses project evidence and primary sources and keeps the same acceptance. The [composition reference](../plugins/sdlc/skills/system/references/composition.md) holds the rules.

![Route, compose and hand off; an activity reaching other plugins through the six connection types; and the fallback when nothing is installed](images/capabilities-connect.svg)

> One-liner: missing guidance never lowers the bar; it only changes where the evidence comes from.

## How does Conditor fit a software factory?

A software factory is a setup where agents pick up queued work and return changes for people to approve. Conditor does not run agents or enforce controls. It defines the records that travel with the work, the JSON Schema [ports](../plugins/sdlc/skills/system/references/ports/README.md), and the host enforces leases, isolation, scoped credentials, an independent reviewer and approval pinned to the commit. A missing capability changes the evidence, not the standard.

![One ticket in eight numbered steps across three lanes: your product team, Conditor and your factory software, with the ports they exchange](images/factory-fit.svg)

The [reference](reference.md#software-factory) has the ownership and transport detail.

> One-liner: Conditor says what must be true; the host makes it hard to skip.

## Who does what?

Roles map onto phases: a product manager and an architect lead requirements, an engineer and QA lead testing, and an SRE and a security engineer lead maintenance. One person can cover several roles. The [roles table](reference.md#roles-across-the-phases) has the detail.

![Roles against the strategy step and the seven phases: which role leads and which contributes in each](images/roles-lifecycle.svg)

> One-liner: a lead owns the phase's decision; a contributor brings evidence to it.

## What do the checks prove?

Repository checks confirm structure: manifests, metadata, links, packaging and generated tables. They do not prove that an agent picks the right skill or builds a working application. The [evaluation suite](../evals/README.md) measures behavior on fixture-scale work and records its limits.

> One-liner: a passing check describes its revision, not the application.
