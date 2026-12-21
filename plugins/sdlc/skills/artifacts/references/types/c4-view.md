# C4 view: the boundary, responsibilities and dependencies

A **C4 view** explains one level of a system's structure: the system boundary, the actors and external systems, the major elements and the dependencies that cross a consequential boundary. It is a part of the [software design description](sdd.md), at context, container or component level. It is not the architecture itself and does not claim implementation by existing. A [sequence view](sequence-view.md) explains ordering and failure; a C4 view explains structure, responsibility and dependency.

| Field | Value |
| --- | --- |
| Set | Part of the software design description |
| Standard | C4 model (context, container and component levels) |
| Answers | What is inside the boundary, what does each element own, and which dependencies cross a boundary that matters? |
| Absorbs | Static dependency maps, trust and deployment boundaries at the level shown |
| Default home | SDD chapter 3 (context) or chapter 5 (containers and components) in `docs/architecture/`; a proposed view may sit in the design record or ECR until reconciled |
| Status | `current`, `proposed`, `mixed` or `retired`. A mixed view labels its parts. |
| Written by | `design` for proposed views. Current views are updated with the SDD by the activity that changes the structure. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The [diagram lifecycle](../diagram-lifecycle.md) covers which phase owns which view and how proposed views are reconciled.

## Reader questions

A reader who must change or operate the system must be able to answer:

1. What is inside the system boundary, and what is outside it?
2. Who are the actors and external systems?
3. What are the major elements, and what does each own?
4. Which dependencies cross a trust, data or deployment boundary?
5. Is this the current system or a proposed target?
6. What evidence supports the view, and what is unknown?
7. Can I understand the important relationships from the text if the diagram does not render?

## Contract

```markdown
# <System or scope>: C4 <level> view

## Status and scope
Current, proposed or mixed; the level (context, container or component); the
system boundary and the revision or date.

## Actors and external systems
Who uses the system, what external systems it depends on and why.

## Elements and responsibilities
Each element, what it owns and the relationship that matters.

## Dependencies
Directed dependencies, protocols or relationships, and the boundaries they cross.

## Text equivalent
A short prose explanation of the important relationships for non-rendering readers.

## Evidence and uncertainty
Source, contracts, runtime observation, decisions and unknown or inferred edges.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

A proposed view is not current architecture. A view does not establish that the implementation or runtime behavior exists; compare it with source, contracts and observed behavior.

## Write it well

### Choose the view

| Question | View |
| --- | --- |
| What is inside the boundary, who uses it, what are the major elements and what crosses a trust, data or deployment boundary? | C4 context, container or component view |
| What happens in what order, which work is synchronous or asynchronous, and what changes on rejection, timeout, retry, cancellation or partial failure? | [Sequence view](sequence-view.md) |

A C4 view does not replace a sequence view, the [data model](data-model.md), a deployment view or source evidence. Choose the shallowest level that answers the question: context for the boundary and actors, container for applications and stores, component only where internal responsibility or coupling needs explanation.

### Shared view rules

These rules apply to C4 and sequence views alike.

- Keep one story per view; do not mix context and component detail.
- Name elements and participants by responsibility, not repository folder.
- Use arrows for dependency direction or message order, with a legend when notation is ambiguous.
- Label intent, not only transport.
- Separate current and proposed; never relabel a proposal as current.
- Link source, contracts, decisions, tests or observed evidence for the claims.
- Keep a usable text equivalent for readers who cannot render the diagram.
- Do not use color alone to convey status.
- Do not imply delivery, production behavior or a working integration from a diagram alone.

### C4 specifics

- Show the trust, data or deployment boundaries that change the meaning of a dependency.
- Label each dependency with the protocol or relationship where it matters.
- Show every external actor and system the boundary depends on; a context view that hides one misleads the reader.

### Common failures

- a box for every folder or package;
- unlabeled arrows;
- a context view that hides an external actor or trust boundary;
- elements that do not exist in the system;
- mixing current and proposed elements without labels;
- a proposed target presented as implemented;
- no text equivalent or evidence;
- color as the only status signal.

## Readiness checks

- Can a reader identify the boundary and the elements that matter?
- Does each element have a clear responsibility?
- Are the important dependencies labeled and directed correctly?
- Are trust, data and deployment boundaries shown where they change the meaning?
- Are current and proposed states unmistakable?
- Is the view supported by source, contract, test or decision evidence?
- Is there a usable text equivalent?

## Handoff

The design, implementation or operations reader needs the level, boundary, elements, responsibilities, directed dependencies, current or proposed status, revision or date, evidence and the decision the view supports. The implementer should know which parts are proposed and which are already true. Reconcile the current view in the SDD after verified implementation. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Invoicing: C4 container view

## Status and scope
Current at a1b2c3d. Boundary: the invoicing product; payment provider and email
service are external.

## Elements and responsibilities
- Web app (React): accountant UI; holds no business rules.
- API (Node.js): tenant and role checks, invoice lifecycle, totals.
- Database (PostgreSQL): invoices, customers, payments. Owned by the API.
- PDF worker: renders issued invoices from a queue.

## Dependencies
Web app -> API: HTTPS JSON, session cookie. API -> payment provider: REST,
crosses the trust boundary. API -> queue -> PDF worker: asynchronous.

## Text equivalent
The web app calls only the API. The API alone writes the database and calls the
payment provider; PDF rendering happens later in the worker.

## Evidence and uncertainty
`api/src/payments/client.ts`, `deploy/compose.yaml`. Unknown: whether the
worker reads the database directly in production.
```
