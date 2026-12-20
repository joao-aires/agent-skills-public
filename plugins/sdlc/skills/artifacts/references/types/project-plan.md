# Project plan: the milestones and tickets that deliver the product

The project plan breaks accepted product direction into milestones, slices and tickets, and records whether each milestone is ready to start. A milestone is a group of slices that delivers a demonstrable outcome. The plan is delivery planning: product priorities stay with the [roadmap](roadmap.md) and product management, and the tickets themselves live in the tracker as [issues](issue.md).

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | None formal; a milestone plan with a work breakdown that borrows work breakdown structure (WBS) practice |
| Answers | Which milestones and tickets deliver it? |
| Absorbs | Milestone definitions, entry and exit criteria, work breakdown, predicted touched paths, dependencies, hotspot owners, parallel plan, ticket index, milestone status and readiness |
| Default home | Engineering workspace or `docs/plan/`; tickets live in the tracker as issues |
| Status | Document: `proposed`, then `accepted`. Each milestone: `planned`, `in progress`, `done` or `dropped` |
| Written by | `plan`; updated as milestones start and finish and when scope changes |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A delivery lead, developer or agent who was not in the conversation must be able to answer:

1. Which milestones exist, in what order, and what demonstrable outcome does each deliver?
2. What must be true before a milestone starts: which documents accepted, decisions closed, accounts and access ready?
3. What must be true before a milestone is done: which acceptance criteria and test plan gates?
4. Which slices and tickets make up each milestone, and what does each ticket implement?
5. Which dependencies, internal or external, constrain the order, and which tickets can run at the same time?
6. Is the next milestone ready, ready with limits or not ready, and what is missing?
7. Where is each ticket tracked, and what is its status?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of an epic: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

```markdown
# <Product> project plan

Route: epic — intake ✓ → define ✓ → plan ✓ → M1: analyze ✓ → design ▸ proposed → plan
Situation: web app and API (frontend, backend); all areas; TypeScript, PostgreSQL

- **Status:** proposed | accepted
- **Owner:**
- **Product direction:** roadmap or PRD link

## Milestones
For each milestone: outcome, slices, status, entry criteria, exit criteria, readiness.

### <Milestone ID and name>
- **Outcome:** what can be demonstrated when it is done
- **Status:** planned | in progress | done | dropped
- **Entry criteria:** documents accepted, validation evidence accepted for each component type, decisions closed, accounts and access ready
- **Exit criteria:** acceptance criteria (AC IDs) and the test plan's gates for this milestone
- **Readiness:** ready | ready with limits | not ready; what is missing, loose ends, recommendation

## Work breakdown
Milestone, then slices, then tickets. Each ticket: tracker link, SRS IDs, software design description sections, screens, predicted touched paths, interfaces consumed and produced, dependencies, capability tier and check. Without a tracker, each ticket is an issue file in `docs/issues/`, which carries its route line and status, and the index links it.
Parallel plan: critical path, first ready batch, frontier width, a step-by-lane table, the trade-off chosen, and a note when sequential work is cheaper.

## Dependencies
Internal and external dependencies, with owner and needed-by milestone.
Hotspots: shared files such as routers, migrations, lockfiles and generated files, each with its owner or handling.

## Risks and assumptions
Delivery risks and assumptions that affect order or readiness, with owners.

## Changes
Scope changes to milestones, with date and reason.

## Sources and expertise
One row per section above: the skill or source consulted, or "not applicable" and why.

## Expertise by step
One line per step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

A ticket points at its sources instead of restating them: the [SRS](srs.md) IDs it implements, the [software design description](sdd.md) sections it follows and the [design spec](design-spec.md) screens it builds. A ticket that cannot name its sources is not ready.

## Write it well

- **Milestones by outcome.** Name each milestone by what a person can see or do when it is done, such as "a client can book and cancel a slot", not by a layer or a phase ("backend done").
- **Slices are vertical.** A slice crosses the layers it needs to deliver a small piece of the outcome, so it can be built, tested and shown on its own. Break slices into tickets that one person or agent can finish and verify.
- **Tickets in the work-order shape.** Each ticket states its goal, its sources (SRS IDs, design description sections, screens), its acceptance criteria, its dependencies and the paths it will probably touch, so it can go to a tracker or a factory queue. The [issue](issue.md#issues-as-work-orders) reference maps a ticket onto the [work order](../../../system/references/ports/README.md#work-order) port.
- **Touched paths are predictions.** List the modules, tests, migrations and shared files each ticket will probably write, marking proposed paths. Tickets whose paths overlap depend on each other, share an enabling ticket or go through a named hotspot owner. Implementation refines the paths into the work order's write set. [Parallel breakdown](../../../plan/references/parallel-breakdown.md) covers enabling contract tickets, hotspots and when sequential work is cheaper.
- **Entry criteria are concrete.** List the documents that must be accepted, the decisions that must be closed (DEC- IDs, ADRs) and the accounts, environments and access that must exist. "Design ready" is not a criterion; "SRS FR-booking-* accepted" is.
- **Exit criteria come from the test plan.** Copy the milestone's gates from the [test plan](test-plan.md) and add the acceptance criteria the milestone must pass. Do not invent separate quality bars.
- **Readiness answer.** For the next milestone, answer ready, ready with limits or not ready. List what is missing, the loose ends and a recommendation. "Ready with limits" names the limits and who accepted them.
- **Just in time.** Plan the next milestone in detail and later ones as outcomes. Standing documents are written per milestone, so later milestones may legitimately have documents still proposed.
- **Priorities belong elsewhere.** If a scope question is really a product priority, take it to product management and the roadmap. The plan sequences what product direction has accepted.

Common failures:

- Milestones defined as phases or layers with no demonstrable outcome.
- Tickets that restate requirements instead of citing SRS IDs, so the two drift.
- Entry criteria missing accounts, credentials or access, discovered on the first day of work.
- Exit criteria that differ from the test plan's gates.
- A readiness question answered "yes" without listing what was checked.
- The full backlog for all milestones written up front and left stale.
- Tickets planned as parallel that write the same router, migration sequence or lockfile, found only as merge conflicts.

## Readiness checks

- Does each milestone state a demonstrable outcome?
- Does each milestone have entry criteria naming documents, the validation evidence for each component type, decisions, and accounts and access?
- Do the exit criteria cite acceptance criteria and the test plan's gates for that milestone?
- Is the next milestone broken into slices and tickets?
- Does every ticket in the next milestone cite SRS IDs, and where relevant design description sections and screens?
- Does every ticket have a tracker link or a stated reason it is not yet filed?
- Are dependencies owned and placed against a milestone?
- Does every ticket in the next milestone predict its touched paths, and does each overlap have a dependency or a named hotspot owner?
- Does the next milestone carry a readiness answer with what is missing and a recommendation?

## Handoff

The tracker or factory queue receives the tickets. `implement` picks up one ticket and prepares within it. `test` and `release` use the exit criteria to decide when a milestone is done. Product management receives scope questions that are priorities. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

> ### M1: A client can book a slot
>
> - **Outcome:** a signed-in client finds a practitioner, books a free slot and sees it in "My bookings".
> - **Status:** planned
> - **Entry criteria:** SRS FR-booking-001 to 004 accepted; SDD sections 5.2 (booking service) and 8.1 (concurrency) accepted; DEC-002 (identity provider) closed; staging account and OAuth client created.
> - **Exit criteria:** AC-010 to AC-013 pass in staging; test plan M1 gates pass on the release candidate.
> - **Readiness:** ready with limits. DEC-004 (latency target) is open; NFR-perf-001 is excluded from M1 exit, accepted by the tech lead. Recommendation: start M1, close DEC-004 before M2 entry.
>
> | Ticket | Slice | Implements | Design | Screens | Touches | Depends on |
> | --- | --- | --- | --- | --- | --- | --- |
> | [#39](https://example.invalid/issues/39) Booking schema and API contract | Booking | FR-booking-001 | SDD 5.2 | n/a | `db/migrations/`, `api/openapi.yaml`, `booking/types.ts` (proposed) | none |
> | [#41](https://example.invalid/issues/41) Reserve slot with conflict check | Booking | FR-booking-001, NFR-sec-004 | SDD 5.2, 8.1 | n/a | `booking/reserve/`, `tests/booking/reserve/` | #39 |
> | [#42](https://example.invalid/issues/42) Booking confirmation screen | Booking | FR-booking-001, DR-booking-002 | SDD 5.2 | Design spec "Confirm booking" | `web/booking/confirm/`, `tests/web/booking/` | #39 |
>
> Parallel plan: #39 lands the contract first; #41 and #42 then run at the same time. Critical path: #39, then #41. Hotspots: #39 owns `api/openapi.yaml` and the migration sequence for M1; the generated API client is regenerated on the integration branch after each merge.
