# Software requirements specification (SRS): the testable requirements the product must meet

The SRS is the standing list of requirements for the whole product. Each requirement has a stable ID, a status and, where it applies, a measurable target. It is not the PRD, which owns the problem, users and value, and it is not the ECR, which records one change and points at SRS IDs instead of restating them.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | ISO/IEC/IEEE 29148 (software requirements specification content) |
| Answers | Which testable requirements must hold? |
| Absorbs | Use cases and user stories as requirement sources, quality attributes and targets, constraints, interface requirements (summary; the [API specification](api-spec.md) holds the contract), data requirements, security and privacy requirements (IDs produced by the [security and privacy design](security-and-privacy.md)), acceptance criteria |
| Default home | Application repository `docs/requirements/srs.md`, or the product documentation home |
| Status | Document: `proposed`, then `accepted`. Each requirement: `proposed`, `accepted` or `superseded` |
| Written by | `analyze` with `requirements-engineering`; a change that alters a requirement updates it |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A designer, tester or planner who was not in the conversation must be able to answer:

1. Which requirements are accepted, which are still proposed, and who decides the open ones?
2. What does the product do for each actor, including the denied and failure paths?
3. Which quality targets apply, under which conditions, and how is each measured?
4. Which constraints, interfaces and data obligations limit the design?
5. Which acceptance criteria prove each requirement, and where is the evidence?
6. Which source (PRD goal, use case, decision or regulation) justifies each requirement?
7. Which IDs can an ECR, a test or a ticket cite?

## Contract

```markdown
# <Product> software requirements specification

- **Status:** proposed | accepted
- **Owner:**
- **Sources:** PRD, research, decisions, regulations

## Scope and context
Product boundary, actors, operating environment and what is out of scope.

## Functional requirements
FR-<area>-NNN: actor, trigger, observable result, denial or failure path, source, priority, status.

## Quality requirements
NFR-<dimension>-NNN: target or tolerance, conditions, measurement method, priority, status.

## Constraints
Technology, regulatory, organizational and compatibility limits, each with its source.

## Interface requirements
External systems and consumers the product must serve, at summary level, linking the API specification.

## Data requirements
Data the product must hold, its retention and integrity obligations, linking the data model when one exists.

## Security and privacy requirements
IDs produced by the security and privacy design, in the same FR/NFR form.

## Design requirements
DR-<surface>-NNN for user-facing or contract obligations, linking the design spec.

## Acceptance criteria
AC-NNN: requirement IDs covered, check, environment and evidence.

## Open decisions and assumptions
DEC-NNN and ASM-NNN with owner, needed-by date and status.

## Traceability
Requirement to source, design section, test and ticket.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

The ID prefixes, table forms and stability rule are owned by the [ECR requirements section](ecr.md#3-requirements-and-acceptance); the SRS uses the same IDs so that an ECR, a test plan and a ticket cite one identifier. Once a design, test or ticket references an ID, the ID does not change. A requirement that no longer holds becomes `superseded` with a link to its replacement; it is not deleted or renumbered.

## Write it well

- **One requirement, one statement.** Write each as an observable obligation: actor, trigger, result. Split compound requirements so each can pass or fail on its own.
- **Testable targets.** A quality requirement states a number or tolerance, the conditions (load, data size, population, failure) and how it is measured. "Fast" and "secure" are not requirements. If the target is not decided, record the requirement as `proposed` with a DEC- entry and an owner rather than inventing a number.
- **Sources.** Derive requirements from use cases, user stories, the PRD, research, decisions and regulations. Keep the source link on the requirement. A user story stays in the backlog or PRD; the SRS keeps the obligation it produces.
- **Interfaces and data at summary level.** State what the product must provide or accept. The [API specification](api-spec.md) owns operations, errors and versioning; the [data model](data-model.md) owns entities and fields.
- **Security and privacy.** Copy the requirement IDs that the [security and privacy design](security-and-privacy.md) produces. Do not repeat the threat analysis here.
- **Per-requirement status.** The document can be accepted while some requirements remain proposed, as long as the proposed ones are marked and owned. This lets a milestone start on the accepted subset.
- **Just in time.** Write the requirements the next milestone needs, and mark later areas as out of scope for now. A greenfield product does not need the full SRS before the first slice.
- **Size.** A small product may keep the SRS as one file of tables. Split by area only when one file becomes hard to navigate, and keep one ID space.

Common failures:

- Requirements restated in ECRs or tickets in slightly different words, so two versions drift.
- Quality attributes listed without targets, conditions or a measurement method.
- Requirements that prescribe a design mechanism without a stated reason.
- Missing denial, partial and failure paths.
- IDs renumbered after tests or tickets cite them.
- Topic files ("permission mapping", "notification rules") created beside the SRS instead of sections or requirements inside it.

## Readiness checks

- Does every requirement have a stable ID, a status and a source?
- Can each functional requirement pass or fail on an observable result?
- Does each quality requirement state a target, conditions and a measurement method, or an open DEC- entry with an owner?
- Are denial and failure paths stated where they change the promised behavior?
- Do interface and data requirements link the API specification and data model instead of duplicating them?
- Are the security and privacy requirements present as IDs from the security and privacy design?
- Does every accepted requirement map to at least one acceptance criterion?
- Are open decisions and assumptions owned and dated?
- Are the requirements the next milestone needs accepted?

## Handoff

`design` needs accepted requirements and quality targets to choose and justify the design. `test` maps the [test plan](test-plan.md) to SRS IDs. `plan` points each ticket in the [project plan](project-plan.md) at SRS IDs. An [ECR](ecr.md) cites the IDs it implements or changes and updates the SRS when the change alters a requirement. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

> **Functional requirements**
>
> | ID | Area | Requirement | Source | Priority | Status |
> | --- | --- | --- | --- | --- | --- |
> | FR-booking-001 | Booking | A signed-in client can book a free slot with a listed practitioner; the slot becomes unavailable to others within 2 s. If the slot was taken meanwhile, the client sees "slot no longer available" and no booking is created. | PRD goal G2 | Must | Accepted |
>
> **Quality requirements**
>
> | ID | Dimension | Target | Conditions | Measurement | Status |
> | --- | --- | --- | --- | --- | --- |
> | NFR-perf-001 | Latency | p95 booking confirmation under 800 ms | 200 concurrent clients, 10k practitioners | Load test in staging, k6 script `perf/booking.js` | Proposed (DEC-004, owner: tech lead, by M2) |
>
> **Acceptance**
>
> AC-012 covers FR-booking-001: two clients book the same slot concurrently in staging; exactly one booking exists and the other client sees the conflict message.
