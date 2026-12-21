# Software design description (SDD): how the system is built and why

A **software design description** explains the system's structure, runtime behavior, interfaces, deployment, cross-cutting concepts and consequential decisions. It is a standing document: it describes the product as a whole and holds proposed sections next to current ones. A change record such as an ECR or RFC describes one change and links the SDD sections it affects.

Its parts are the views: [C4 views](c4-view.md), [sequence views](sequence-view.md), [state machines](state-machine.md) and the [data model](data-model.md). Each part has its own reference and may live in its own file; the SDD links each part from the chapter it serves.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | arc42 (12 chapters) for structure, with C4 for structural views. The term follows IEEE 1016. |
| Answers | How is the system built, how does it behave, and why is it built that way? |
| Absorbs | Technology constraints (chapter 2), integrations, deployment topology, identity and permissions (the permission model), domain model and ontology (the data model part and the glossary), and AI design (prompts, evaluation, cost) for AI components. A small system may keep the [security and privacy design](security-and-privacy.md) as a chapter. |
| Default home | Application repository `docs/architecture/`, with an index and one file per view where useful. A multi-repo system may use a dedicated architecture repository. |
| Status | Per section: `proposed`, `accepted`, `current`, `mixed` or `retired`. A new SDD starts `proposed`; a section becomes `accepted` when its design is accepted and `current` once it is implemented and evidenced at a linked revision. |
| Written by | `design` writes proposed sections. Current-state sections are written from discovery by `setup`, `run-quality-review` or any activity that changes the structure. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The [software type](../software-types.md) of each component decides which sections are required: for example, a domain model and permission model for a multi-tenant backend, AI design for an AI component, and integrations wherever the system calls an external system.

## Reader questions

A reader who was not in the conversation must be able to answer:

1. What is the system boundary, and what is outside it?
2. What are the major containers and components, and what does each own?
3. How does a critical operation move through authority, validation, state and an external effect?
4. Where is data owned, stored, cached or projected?
5. How is the system deployed, and what differs between environments?
6. Which interfaces, integrations and contracts do consumers and providers depend on?
7. Which quality attributes and failure paths matter?
8. Which constraints and decisions shape the design, and where are they recorded?
9. What is implemented now, what is proposed, and what is unknown?

## Contract

```markdown
# Software design description: <system>

## 1. Introduction and goals
Scope, revision and status per section; the main requirements and the top
quality goals (link the SRS); stakeholders. Navigation to every view.

## 2. Constraints
Technology, platform, organizational and regulatory constraints the design must
respect. Each constraint links the ADR that records its reason.

## 3. Context and scope
System boundary, actors, external systems and their responsibilities.
C4 context view.

### Integrations
Each external system: purpose, contract (link the API specification or
provider documentation), authentication, data exchanged, failure behavior
(timeouts, retries, degraded mode) and owner.

## 4. Solution strategy
The few fundamental choices (technology, decomposition, quality approach) and
how they meet the goals in chapter 1.

## 5. Building block view
Containers and selected components, their responsibilities, protocols and
trust boundaries. Component inventory with each component's software type and
constraints as notes. C4 container and component views.

## 6. Runtime view
Critical journeys, external interfaces, startup and release, failure and
recovery. Sequence views; state machines for entities or workflows with
meaningful states.

## 7. Deployment view
Environments, nodes or processes, storage, networks, release jobs, trust
boundaries and environment differences.

## 8. Cross-cutting concepts
Concepts that apply across building blocks. Include those the software type
requires:
- Data: canonical stores and ownership summary; link the data model.
- Identity and permissions: actors, roles, tenancy, permission checks and
  where they are enforced.
- Security and privacy: link the security and privacy design, or hold it here
  as a chapter for a small system.
- AI design: prompts, models, evaluation, cost and fallback.
- Observability, error handling, configuration and other shared concepts.

## 9. Architecture decisions
Links to accepted ADRs, with one line on what each constrains.

## 10. Quality requirements
Quality scenarios that make the SRS quality targets concrete; the mechanism
that meets each and how it is verified. Link the SRS IDs.

## 11. Risks and technical debt
Known risks, debt and their consequences; unknown rationale and open questions.

## 12. Glossary
Domain and system terms used across the SDD and its parts; the ontology where
the domain needs one.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Not every system needs every chapter at full depth. A small application may need only goals, a context view, a container view and one runtime sequence for its critical journey. Mark a chapter "not applicable" with a reason rather than filling it.

### Required content

For each chapter or view:

- **Scope and status.** What part of the system it covers, at which revision, and its status.
- **Component inventory.** Each component's software type (frontend, backend, AI or library/CLI) and its platform or domain constraints. Record constraints such as a browser extension, REST service, multi-tenant SaaS or LangChain stack as notes, not as new types.
- **Elements and responsibilities.** Named elements, what each owns, and the relationships that matter.
- **Text equivalent.** A short prose explanation of the important relationships, so the view is usable when the diagram does not render.
- **Evidence links.** Source paths, contracts, tests, runtime observations or decisions that support the claims. Link exact revisions where the claim depends on them.
- **Uncertainty.** Unknown rationale, unverified deployment state, unowned boundaries and open decisions.
- **Navigation.** A link from the docs index and between related views. A reader should not have to guess where the SDD starts.

A diagram does not establish architectural truth by itself. A clean C4 view can still be wrong; compare it with source, contracts and observed behavior.

### Current and proposed

Keep the distinction explicit in every section:

- **Current** means implemented and evidenced at a linked revision.
- **Proposed** means designed but not yet implemented. A proposed section may be `accepted` before it is built.
- **Mixed** means part of the section is current and part is proposed; label the parts.
- **Retired** means no longer authoritative; link the replacement.

Never overwrite a current section to match a proposal. On a greenfield product the SDD starts proposed and sections move to current as they are built. On an existing system, keep a proposed change to a current section in a labeled proposed subsection or in the ECR or RFC. Reconcile the current section after implementation and link the decision that authorized the change.

### Maintenance

| Change | Update |
| --- | --- |
| System boundary, external dependency or trust boundary | Chapter 3 context and integrations; chapter 5 |
| New or changed technology constraint | Chapter 2 and the ADR that records the reason |
| Component responsibility or coupling | Chapter 5 building block view |
| Critical journey, authority, state or external effect | Chapter 6 runtime view and the data model |
| Public interface or contract | Integrations, chapter 6 and the API specification |
| Persistence, ownership or migration | Data model; chapter 8 data concept |
| Roles, tenancy or permission checks | Chapter 8 identity and permissions |
| Deployment topology or release process | Chapter 7 deployment view |
| Quality target, failure or recovery behavior | Chapter 10, chapter 6 failure paths, runbook and SLO links |
| Accepted consequential decision | Chapter 9 and the affected chapters |

Update the SDD when the implemented system changes. A proposed change updates proposed sections first; current sections change only when implementation evidence justifies it.

## Write it well

### Scope and discovery modes

Discover the requested product or feature, repositories, documents and target output. Begin with the narrow relevant paths and expand when a dependency requires it. Accept any architecture: monolith, browser, VM, container, serverless, batch or managed service.

- **Interactive:** inspect the available evidence first, then resolve ambiguous scope and critical user tasks.
- **Setup or feature:** map existing and proposed boundaries and trace the affected journey, including migrations and new dependencies. Separate proposed design from observed implementation.
- **Recurring review:** compare a supplied base revision with current sources, refresh affected nodes and flows, keep stable IDs and provenance, and report contradictions or missing owners without inventing answers.

A bounded feature can return only the affected trace and evidence gaps; durable current-state knowledge belongs in the SDD. When you write current-state sections from discovery, read the [current-state mapping](sdd-current-state-mapping.md) companion for the discovery steps, evidence model and view patterns.

Keep evidence beside the relationship it supports. A package import shows a code dependency; a configured client and its call site can show a runtime dependency; deployment configuration shows intended hosting. These support different claims. Record uncertainty instead of making the architecture look more complete than the sources permit.

### Trace a feature before changing it

For bounded feature work, begin with a comparable behavior or the entry point being changed. Follow its actual calls and transformations through permission checks, domain logic, stored changes and the result its consumer sees. Locate the tests and configuration that exercise that path. Expand the investigation when a dependency or conflicting source changes your understanding; a folder tour alone does not show how the feature works.

Keep a compact trace with navigable code references:

- where the behavior starts;
- which components own its decisions and effects;
- what existing pattern can be reused;
- what remains uncertain.

Distinguish current behavior from a proposed extension. Pass the trace into design so the proposal can name integration points and explain departures from existing patterns. When you rely on another actor's exploration, read the critical source yourself; a summary points to evidence and does not replace it.

### Shape the chapters

- Start from a reader question and choose the shallowest view that answers it. One story per view; do not mix context and component detail. The [C4 view](c4-view.md) and [sequence view](sequence-view.md) references own view craft.
- Name elements by responsibility, not by repository folder. Give each a clear boundary and label directed dependencies with the protocol or relationship where relevant.
- Analyse important interfaces rather than listing endpoints: resource identity, operations and lifecycle, actor or tenant scope, request and response schemas, validation, side effects, errors, concurrency, idempotency, pagination, time and units, events and compatibility. Check generated contracts against code; a declared response or media type may omit runtime behavior.
- Connect requirements to design mechanisms and verification. Explain tradeoffs and operational consequences: security and privacy, availability, recovery, observability, performance and cost, process-local state and scaling. Unknown rationale or unapproved SLOs stay open in chapter 11.
- Keep constraints in chapter 2 short and put their reasons in ADRs. A constraint without a recorded reason is an open question.
- For each integration, state what happens when the external system is slow, wrong or absent. A list of providers without failure behavior does not help an operator.
- Keep volatile live replicas, tags and tuning in timestamped observations rather than static architectural truth. Omit secrets and personal data.
- Validate references and diagram participant names against the evidence; mark inferred or proposed edges with explicit labels. Do not force components into microservices or invent acronym expansions.
- Reconcile the SDD when boundaries, interfaces or deployment change. Update the affected views and dependent journeys rather than recreating the baseline.

Hand journey definitions to available reliability expertise, incident scope to incident investigation expertise, and procedure gaps to operating-procedure expertise when appropriate. The SDD stays useful without them.

### Common failures

- a folder tree presented as architecture;
- a catalogue of repository names with no journeys or responsibilities;
- diagrams with no text equivalent or evidence;
- a proposed target presented as current;
- every chapter filled at full depth for a small system;
- interfaces, integrations or data ownership omitted;
- deployment described from configuration without observed state;
- constraints or decisions buried in prose instead of chapter 2 and linked ADRs;
- stale views after a boundary change;
- unlabeled arrows, invented acronym expansions or components forced into an assumed architecture.

## Readiness checks

Read the SDD as a new contributor and as an operator. Use the [cold-reader test](../quality-bar.md#3-reader-sufficiency).

- Can you locate the component responsible for a behavior?
- Can you trace a critical operation, identify authority and commit boundaries, and explain a failure or retry?
- Do you know where data is owned and which interfaces and integrations are contractual?
- Does each integration state its failure behavior?
- Are the sections the software type requires present, or marked not applicable with a reason?
- Does each constraint link the ADR that records its reason?
- Is the status of every section clear, with current and proposed parts labeled?
- Are the decisions and evidence reachable?
- Can you understand the important relationships from the text if the diagram does not render?

Check source mappings, exact interfaces, cross-view names and current or proposed consistency. Parse and render diagrams with the project's available tooling and inspect readability as well as syntax. Report rendering and architectural truth as separate limitations: a rendered diagram can still misstate the system, and a stored diagram can fail to render for the intended reader. Generated schemas and link checks cannot prove architectural truth, full authorization or provider behavior.

## Handoff

The design, implementation and operations reader needs the current and proposed sections, component responsibilities and types, interfaces and integrations, data ownership, deployment, decisions and evidence. Link the sections rather than copying them into a change record. When the work is a bounded trace, hand over the starting point, owning components, reusable pattern and remaining uncertainty. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Software design description: Invoicing

## 1. Introduction and goals
Covers the invoicing web app, API and PDF worker. Chapters 3, 5 and 7 current
at a1b2c3d; chapter 6 "Send reminder" proposed (ECR-42). Top quality goals:
invoice totals never change after issue (SRS-Q3); PDF ready within 10 s p95.

## 2. Constraints
- PostgreSQL 16 only; managed by the platform team (ADR-0004).
- Tenant data stays in the EU region (ADR-0007).

## 3. Context and scope
Accountants use the web app; the API calls the payment provider and the
email service. Context view: `context.md`.

### Integrations
- Payment provider: REST, OAuth client credentials. Timeout 5 s, three retries
  with an idempotency key; during an outage invoices stay "awaiting payment".

## 6. Runtime view
- Issue invoice (`runtime/issue-invoice.md`): the API checks tenant and role,
  locks totals in one transaction and queues the PDF job. Current.
- Send reminder (`runtime/send-reminder.md`): proposed, ECR-42.

## 8. Cross-cutting concepts
- Identity and permissions: roles owner, accountant and viewer per tenant;
  checked in the API policy layer, never in the client.
- Data: see the data model.

## 11. Risks and technical debt
- The PDF worker keeps fonts on local disk; scaling past one node is untested.
```
