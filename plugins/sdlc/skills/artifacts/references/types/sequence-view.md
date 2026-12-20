# Sequence view: the order and the failure path

A **sequence view** explains how one operation, event or job moves between participants: the order, the synchronous and asynchronous work, the branches and the failure or recovery path. It is a part of the [software design description](sdd.md), in its runtime view. It is not a contract, a static dependency map, a [state machine](state-machine.md) or proof that an integration works. For structure and dependencies, use a [C4 view](c4-view.md).

| Field | Value |
| --- | --- |
| Set | Part of the software design description |
| Standard | UML sequence diagrams |
| Answers | What happens, in what order, between which participants, and what changes when a step fails? |
| Absorbs | Runtime journeys, dataflow walkthroughs, startup and release sequences, failure and recovery paths for one scenario |
| Default home | SDD chapter 6 (runtime view) in `docs/architecture/runtime/<journey>.md`; a proposed sequence may sit in the design record or ECR until reconciled |
| Status | `current`, `proposed`, `mixed` or `retired`. A sequence does not establish deployed behavior. |
| Written by | `design` for proposed views. Current views are updated with the SDD by the activity that changes the behavior. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The [diagram lifecycle](../diagram-lifecycle.md) covers phase ownership and reconciliation.

## Reader questions

An implementer or operator must be able to answer:

1. What starts the operation, and which actor triggers it?
2. Which participants are involved, and what does each own?
3. What happens in what order?
4. Which work is synchronous, asynchronous or fire-and-forget?
5. What changes on rejection, timeout, retry, cancellation or partial failure?
6. Where does completion become authoritative?
7. Is this current or proposed behavior?
8. Can I follow the main path and one failure path from the text if the diagram does not render?

## Contract

```markdown
# <Operation or scenario>: sequence view

## Status and scope
Current, proposed or mixed; the operation, trigger and revision or date.

## Participants
Each participant and its responsibility.

## Main path
Ordered calls, events or state changes with intent labels.

## Branches and failure
Success, rejection, timeout, retry, cancellation, partial failure and recovery.

## Completion
The observable result and where completion becomes authoritative.

## Text equivalent
The main path and one consequential failure path in prose.

## Evidence
Contract, source, test, runtime observation or decision supporting the view.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

Follow the shared view rules in the [C4 view](c4-view.md#shared-view-rules) reference: one story per view, responsibility names, labeled intent, current and proposed kept apart, evidence and a text equivalent.

For sequences specifically:

- Choose the smallest scenario that answers the question.
- Mark synchronous, asynchronous and fire-and-forget messages distinctly.
- Show the branch that changes the decision, not every internal call.
- Show retry, idempotency and duplicate effects where they exist; they are where integrations fail.
- Name the point where completion becomes authoritative, such as a committed transaction or an acknowledged event, separately from what the user sees.
- Keep the sequence consistent with the state machine and data model for the same behavior.

### Common failures

- a happy-path-only sequence;
- ambiguous asynchronous work;
- participants that do not exist in the system;
- hidden retry, idempotency, duplicate effects or partial failure;
- every internal call shown, so the question is lost;
- mixing current and proposed behavior;
- no text equivalent or evidence.

## Readiness checks

- Can a reader follow the operation from trigger to result?
- Are participants and their responsibilities clear?
- Are messages labeled and ordered correctly?
- Is synchronous versus asynchronous work explicit?
- Does the sequence show the failure path that changes behavior?
- Is the completion point named?
- Is the current or proposed status clear and supported by evidence?
- Is there a usable text equivalent?

## Handoff

The implementer or operator needs the scenario, participants, ordering, asynchronous behavior, failure path, completion point, status, revision or date and evidence. Reconcile the current runtime view in the SDD after verified implementation. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Issue invoice: sequence view

## Status and scope
Current at a1b2c3d. Trigger: accountant presses "Issue".

## Participants
Web app (UI), API (rules and totals), database (invoice record), queue and
PDF worker (rendering).

## Main path
1. Web app -> API: issue invoice 812 (sync).
2. API checks tenant and role, locks totals and sets status "issued" in one
   transaction.
3. API -> queue: render PDF 812 (async). API -> web app: 200, issued.
4. Worker renders and stores the PDF; sets pdf_ready.

## Branches and failure
Role check fails: 403, nothing changes. Worker crash: the job is retried three
times; the invoice stays issued and the UI shows "PDF pending".

## Completion
Authoritative when the transaction in step 2 commits.

## Text equivalent
Issuing is synchronous and final once committed; the PDF follows later and may
be retried without changing the invoice.

## Evidence
`api/src/invoices/issue.ts`, test `issue.spec.ts`.
```
