# State machine: states, transitions and denied paths

A **state machine** records the valid conditions of an entity or workflow, the events that change them, the guards, and the transitions that must be denied. It is a part of the [software design description](sdd.md), in its runtime view, and agrees with the [sequence views](sequence-view.md) and [data model](data-model.md) for the same behavior. It is a model, not a UI flow, a list of calls or proof that the implementation enforces it; the implementation and tests own enforcement.

| Field | Value |
| --- | --- |
| Set | Part of the software design description |
| Standard | UML state machines (statecharts) |
| Answers | Which states can this entity or workflow be in, what may change them, and what must never happen? |
| Absorbs | Lifecycle diagrams, status enumerations with their rules, approval and expiry flows |
| Default home | SDD chapter 6 (runtime view) in `docs/architecture/`, or the design record while proposed |
| Status | `current`, `proposed`, `mixed` or `retired`. A model does not establish that illegal transitions are rejected. |
| Written by | `design`. The activity that changes the behavior updates the current model with its evidence. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

An implementer and a tester must be able to answer:

1. Which states exist, and what does each mean?
2. What are the initial, terminal and blocked states?
3. What event moves between states, and what guard applies?
4. Which transitions are denied, and why?
5. What invariant must hold in each state?
6. What happens on retry, duplicate event, concurrency or partial completion?
7. Is this current or proposed behavior?
8. Can I understand the main and denied paths from the text?

## Contract

```markdown
# <Entity or workflow>: state machine

## Status and scope
Current, proposed or mixed; the entity or workflow and revision or date.

## States
Each state, its meaning and the invariant that holds there.

## Initial and terminal states
The starting condition, terminal states and blocked states.

## Transitions
Event, source state, target state, guard and observable result.

## Denied transitions
Invalid or forbidden transitions and how they are rejected.

## Concurrency and retry
Duplicate events, retries, concurrent actors and partial completion.

## Text equivalent
The main path and one denied or failure path in prose.

## Evidence
Source, contract, test or decision supporting the model.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

### When to use one

- an entity or workflow has meaningful states and transitions;
- retries, cancellation, expiry, approval or partial completion matter;
- illegal transitions must be prevented or made explicit;
- several actors or components can change the same state;
- implementation needs a shared model before code.

Do not use a state machine for a simple one-way flow or a static dependency map.

### Structure and quality

- Name states as conditions, not actions.
- Name transitions as events, not implementation methods.
- Keep guards explicit; "it depends" is not a state.
- Show the states that change the decision; do not draw every internal flag.
- Give each transition its observable event or result.
- Separate current and proposed models.
- Link the owning code, contract or decision.
- Keep the model consistent with the sequence views and the data model.

### Common failures

- states that are really booleans or fields;
- a trigger with no guard or owner;
- no terminal or denied state;
- an arrow that hides a retry or duplicate event;
- a state machine that contradicts the sequence view;
- treating the diagram as proof that the implementation enforces it;
- a model nobody can map back to the code or data.

## Readiness checks

- Are states conditions rather than actions or booleans?
- Can you tell which transitions are allowed and which are denied?
- Are guards and invariants explicit?
- Are denied transitions and their handling shown?
- Does the model cover retry, duplicate and concurrent events?
- Does it agree with the sequence and data behavior?
- Is there a text equivalent?
- Can tests be derived from the model, and is its status clear?

## Handoff

The implementer and tester need the states, transitions, guards, invariants and denied paths, with the revision and current or proposed status. The implementer should know what must never happen and how illegal transitions are rejected. Verify enforcement in code and tests before marking the model current. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Invoice: state machine

## Status and scope
Current at a1b2c3d; "overdue" is proposed (ECR-42).

## States
- draft: editable; totals may change.
- issued: totals locked; number assigned.
- paid: payments cover the total. Terminal.
- void: cancelled after issue; a credit note exists. Terminal.

## Transitions
| Event | From | To | Guard | Result |
| --- | --- | --- | --- | --- |
| issue | draft | issued | role accountant; at least one line | number assigned |
| payment settled | issued | paid | sum of payments >= total | receipt emailed |
| void | issued | void | role owner | credit note created |

## Denied transitions
paid -> void and issued -> draft are rejected with 409; edits to an issued
invoice are rejected by the database trigger.

## Concurrency and retry
A duplicate "payment settled" event is ignored by payment ID.

## Text equivalent
A draft is issued, then paid or voided. Nothing returns to draft.
```
