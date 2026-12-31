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

The [standards table](reference.md#standards-behind-the-model) lists each standard, what it established and where Conditor uses it.

"Light" has a precise meaning here:

- **Names and shapes, not ceremony.** A document keeps the sections its standard defines, and a small product may fold one document into another.
- **Depth follows the work.** The work type and risk tier decide which steps run fully, which get a recorded check, and which are skipped.
- **Edit, don't duplicate.** Standing documents are edited in place, and a change record points at them instead of copying them.
- **Honest gaps.** Where no standard exists, such as for the PRD or the project plan, the [catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) says so and names the common practice it follows.

> One-liner: decades of proven practice, applied lightly enough for an agent to follow every time.

## What does it bring, and to whom?

| Role | What it brings |
| --- | --- |
| Developer | Less babysitting: the right questions up front, a summary with evidence to review, sessions that resume, and documents written as part of the work |
| Tech lead or architect | Design reviewed before code, ADRs, traceability from requirement to test, and consistency across everyone's agents |
| Product manager | Vague requests clarified at intake, the PRD and requirements captured, and signals from users and operation turned into work |
| QA | Acceptance criteria, a test plan and evidence for every change |
| SRE or security | Risk tiers that set the review depth, incidents followed by a postmortem and follow-ups, and security reviews and advisories routed as work |
| Engineering manager | One way of working across agents, onboarding through documents, an audit trail, and a fit with software factories |
| Business | A method built so that more of the agents' speed reaches production, with less rework and key-person risk, compliance evidence as a by-product and no lock-in |

These follow from the design; they are not measured results. What has been measured is small and concerns the process itself: see [why the process holds](#why-does-the-process-hold).

> One-liner: every agent follows the same method, at the right depth, and leaves a record people can check.

## Why activities, and what kinds of skill are there?

People ask for outcomes, such as "fix this defect", not for phases. So the unit of work is the **activity**: an engagement with an outcome, a stopping point and a handoff. Other skills support activities without starting work of their own.

| Kind | Owns | Examples |
| --- | --- | --- |
| `activity` | A requested engagement and where it stops | `intake`, `analyze`, `design`, `implement`, `fix`, `review` |
| `method` | Judgment that deepens an activity; the activity keeps the outcome | `software-architecture`, `requirements-engineering` |
| `workflow` | An ordered procedure, usually asked for by name | `letsgo`, `whereami`, `deliver`, `git-contributions`, `grill-me`, `retro` |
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

Agents skip process when nothing reminds them of it, and forget where they were when a session ends. Two small mechanisms cover both: a switch that puts `intake` in front of every request, and a work record that holds the state.

### Why is the process opt-in?

The process pays off for software someone will keep, maintain and release, and only costs time on a throwaway script. So you switch a project on yourself: `/letsgo` writes a `.conditor.md` file at the project's root, or in a parent folder that holds several repositories. [Switch a project on](usage.md#switch-a-project-on) shows it step by step.

The switch is a file in the project rather than a setting, so everyone who works there gets the same process. Text in a session cannot switch it on: the agent may suggest `/letsgo` but never writes the file itself.

### What happens in a switched-on project?

A short session bootstrap tells the agent that a request to build, change, fix or plan software starts with `intake`, however small. One line each turn reminds it to load the current step's skill. You can still name an activity yourself, such as `/fix`, and an active incident starts with `run-incident-response`. [Installation](installation.md#session-bootstrap) covers each client and the off switch.

### What if the work is already under way?

A project often reaches the process with designs, a plan and decisions already made. `whereami` works like a GPS: it finds where each system stands, compares that with what the process would have produced by then, and shows what is off course. A correction counts only when work ahead rests on it, so finished work does not collect new paperwork. What you accept is saved in the **project record**, which every project keeps in one place and one format, and becomes work for `intake`. Each step then updates its part of that record, so anyone can open it and see where the project is and what comes next. Your documents stay where they are. [Pick up existing work](usage.md#pick-up-existing-work) shows it.

### Where is the state kept?

Every routed piece of work has one **work record**, which is the work item itself: the ECR for a feature or improvement, the incident record for an incident, and an issue for everything else, including each ticket. The route's first step opens it before any other work. Without a tracker, it lives in a folder such as `docs/issues/`, never only in the conversation. Its first two lines are the work's state and profile:

```text
Route: bug — intake ✓ → analyze (checked) → design (checked) → fix ▸ → test → review → release
Profile: web app (static frontend); interface; TypeScript, Vite, no backend
```

Each step reads the route line first and updates it at its stop, so a new session or another agent resumes from the file. A tracker column, the pull request and the conversation show this state but do not replace it. Work that looks smaller than its type is reclassified, not quietly shortened. The [work record reference](../plugins/sdlc/skills/system/references/work-record.md) owns the notation.

> One-liner: `intake` is the way in, and the work record says where the work is.

## How do planned tickets get built?

An epic's tickets need someone to run them, and `deliver` is the workflow that does. Given a milestone that `plan` has broken into ready tickets, it runs each ticket's own route in a separate context, in parallel where tickets do not change the same shared state. It asks once before any code, to start the first batch and confirm which model each tier uses. It stops after one review of the whole milestone and asks whether to release. It writes no code itself.

![Deliver running a milestone: plan cuts the tickets, deliver asks before any code, tickets run in parallel in their own worktrees, one review covers them all, and you start the release](images/deliver-milestone.svg)

> One-liner: `plan` cuts the tickets; `deliver` runs each on its own route, and you start the release.

## What starts maintenance work?

A signal from operation, users, suppliers or the business. The activity that processes it raises a work item at `intake`.

The [signals table](reference.md#signals-that-start-maintenance-work) lists each kind of signal, the activity that processes it and the work type it becomes. An alert goes to `run-incident-response`, for example, and a CVE notice to `run-security-maintenance`.

> One-liner: maintenance starts from a signal, and every signal enters through intake.

## Why stopping points, and why ask before moving on?

An agent that keeps going past its brief makes decisions nobody asked for. So each activity stops at a stated point, such as `design` at a decision with no code. It shows what it wrote and where, and names the next activity. Every activity opens with an **At a glance** block that says what it does first, what it produces, where it stops and which skill comes next.

| Stop | What the agent does | Where |
| --- | --- | --- |
| **Check** | Waits until you accept the output, and revises it on your feedback | After `define`, `plan`, `analyze` and `design`: you see the documents, evidence such as a prototype, and each open decision as options with a recommendation; `plan` asks if this is the right way to execute the work |
| **Ask** | Lets you choose what comes next | After `intake` with the route, after `review` with the verified change, and at the end of operations work |
| **Continue** | Hands on without asking | Inside the implement, test and review loop |

The [reference](reference.md#work-types-and-routes) lists the stop for each activity.

Work is not one pipeline. Requirements, design and implementation can each be at a different point, with one focus at a time, and evidence can reopen an earlier decision. The work record's [engagement state](../plugins/sdlc/skills/system/references/work-record.md#when-the-work-needs-an-engagement-state) tracks the focus, open threads and reopens.

![Parallel requirements, design, implementation, testing and operations threads with one focus and reopen paths](images/lifecycle-threads.svg)

Authority is separate from the activity: commit, push, merge, deploy and contact each need their own grant, and installing a skill grants none. [Transitions](../plugins/sdlc/skills/system/references/transitions.md#ask-before-moving-on) and [authority](../plugins/sdlc/skills/system/references/authority.md) own the rules.

> One-liner: each activity stops at a stated point, and you check the ones that decide something.

<a id="connections"></a>
## How do skills find each other?

The agent **routes** to a skill from its description, or a person names it. An activity **composes** a method or outside expertise and keeps its own outcome, and **hands off** to the next activity at a phase boundary.

Expertise is searched for, not hardcoded. The right skill depends on what is being built and what is installed, so each step runs a search before it writes: a small script ranks every installed skill, from any plugin, against the work's profile and the step's own subjects. The step loads what fits, or falls back to primary sources, and records which in the work record. That is how a browser extension pulls in extension skills and a Python service pulls in Python ones, without `sdlc` naming either.

Inside a plugin, a skill links another directly. Across plugins, it names the kind of expertise it needs in a `## Composition` section. The [composition reference](../plugins/sdlc/skills/system/references/composition.md) holds the rules.

![Route, compose and hand off; an activity reaching other plugins through the six connection types; and the fallback when nothing is installed](images/capabilities-connect.svg)

> One-liner: missing guidance never lowers the bar; it only changes where the evidence comes from.

## Why does the process hold?

Instructions alone fade: an agent reads them once and drifts. Conditor puts each one where the agent looks at the moment it matters, and leaves a trace you can check.

| Mechanism | What the agent sees | What you can inspect | Evidence so far |
| --- | --- | --- | --- |
| Session bootstrap, in switched-on projects | "Start with `intake`" when the session begins | A work record exists before any code | Small requests that entered `intake` before editing went from 0 of 9 to 9 of 9 on each of two clients, and the step after it was right in 9 of 9 and 8 of 9 |
| *At a glance* block and a one-line turn reminder | What to do first, what to produce, where to stop and what comes next | The step's document or change, and its stop | Added after trials in which agents skipped steps; no separate rate recorded here |
| Work record | The route line, read at the start of each step | Which steps ran and where the work stopped | After `/letsgo`, a record was opened in 3 of 3 runs on each client; later steps have no recorded rate here |
| Expertise search | A ranked list of installed skills, before writing | `## Expertise by step`: what each step searched, loaded and skipped, with the reason. An empty line means the search was skipped | The script has unit tests; how often agents run it has no recorded rate here |
| Stops | The output to show and the question to ask | Your answer comes before the next step | Not a guarantee: one client skipped the two `/letsgo` questions in 2 of 3 runs and reported the defaults it chose |

These are small trials: three runs per case, small requests, on Claude Code with Haiku and on OpenCode with small or free models. They show the entry works on those clients, not that every route is followed to the end or that the software is better. The [evaluation suite](../evals/README.md#recorded-evidence-and-limits) records the runs and their limits.

The work record is the agent's own account. Each document also ends with `## Sources`, one row per section, so you can check what a claim rests on.

> One-liner: each instruction sits where the agent looks next, and each step leaves a trace.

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
