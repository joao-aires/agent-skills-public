# Data model: the durable facts and their rules

A **data model** explains the logical facts a system keeps, how they relate, who owns them and which rules must remain true. It covers entities, identity, lifecycle, invariants, consistency, retention, access and evolution. It is a part of the [software design description](sdd.md), linked from its cross-cutting data concept. It is not a table inventory, an entity-relationship picture on its own or a copy of the physical schema: the model states what must be true and why, and the schema implements it.

| Field | Value |
| --- | --- |
| Set | Part of the software design description |
| Standard | None formal; entity-relationship modeling |
| Answers | Which durable facts does the system keep, who owns them, and which rules must stay true as they change? |
| Absorbs | Domain model, ontology, entity glossary, retention and deletion rules |
| Default home | Application repository `docs/architecture/data-model.md`. Use a database workspace or package-local documentation when the model belongs to one database or package, and link it from the SDD. |
| Status | Per section: `current`, `proposed`, `mixed` or `retired`. A proposed model is not implemented because it was accepted. |
| Written by | `design` with `domain-modeling`. The activity that changes the durable facts updates the model with its evidence. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A reader who was not in the design conversation must be able to answer:

1. Which system or domain does the model cover, at what revision, and what is out of scope?
2. What are the entities, and what does each represent in the business or system?
3. How do entities relate, with what cardinality, optionality and rule?
4. Who owns each record or aggregate, where is the tenancy or access boundary, and what can another owner read or change?
5. How is each entity identified, and what makes a duplicate?
6. How does a record move through creation, correction, archival and deletion?
7. Which invariants must remain true, and where are they enforced?
8. Which changes must be consistent together, and what happens under concurrency or partial failure?
9. How long is data retained, who may access it, and how is it exported or deleted?
10. How does the model change without breaking existing readers, writers or stored data?
11. What is current, what is proposed, and which decisions remain open?

## Contract

```markdown
# <System or domain> data model

## Scope and status
Systems, stores and domains covered; current, proposed, mixed or retired;
revision; what is out of scope.

## Entities and relationships
Each entity's meaning and granularity; relationships with cardinality,
optionality and the rule each expresses. A text equivalent for any diagram.

## Identity and keys
How each entity is recognized, what must be unique, duplicate detection and
reference stability.

## Ownership and tenancy
Record and aggregate owners; tenant or access boundary; shared and cross-tenant
reads or writes; who may change what.

## Lifecycle
Creation, state transitions, correction, archival, deletion and restoration.

## Invariants
Facts that must remain true; enforcement point or coordinating behavior; what
happens when violated.

## Consistency
Changes that must become visible together; conflict handling; derived stores,
caches, replicas and their authority.

## Retention, access and deletion
Retention periods and reasons; access rules; export and deletion across primary,
derived and backup stores.

## Compatibility and evolution
Supported readers and writers; deprecation window; validation and rollback
limits; link the migration plan for expand, migrate and contract steps.

## Evidence and open decisions
Schema, migrations, constraints, tests, observed data and decisions at a named
revision; unresolved choices and owners.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Physical schema detail (column types, indexes, partitioning, engine constraints and DDL) belongs to database and implementation guidance. Link the schema or migration at a named revision instead of duplicating it. Available database design expertise owns logical and physical design method, keys and migration mechanics; this reference owns the artifact.

### Current and proposed

- **Current** means implemented and evidenced at a linked revision.
- **Proposed** means a target model in the SDD, a design record or a change record, not yet implemented.
- **Mixed** means part of the model is current and part is proposed; label the parts.
- **Retired** means no longer authoritative; link the replacement.

Do not update the canonical current model to match a proposal. Reconcile it after the migration and implementation evidence land.

### Maintenance

| Change | Update |
| --- | --- |
| New or changed entity, relationship or granularity | Entities, relationships and identity |
| Ownership, tenancy or access rule | Ownership and tenancy; access section |
| Creation, correction, archival or deletion behavior | Lifecycle and retention |
| New or changed business invariant | Invariants and its enforcement evidence |
| Transaction boundary, conflict or derived store | Consistency |
| Retention, export or deletion obligation | Retention, access and deletion |
| Schema or compatibility change | Compatibility and evolution; link the migration |
| Accepted consequential data decision | Link the decision record and affected sections |
| Implementation or migration completed | Status, evidence and current versus proposed state |

Update the model when the durable facts or their rules change, not only when a column changes. A migration updates evidence; it does not by itself explain ownership or invariants.

## Write it well

### When to create one

Create a data model when durable facts, ownership, identity or evolution need a reader beyond one change. A single migration can stay in its change record; a model that other teams depend on, or that must survive staff changes, needs its own file. When the domain needs an ontology or a shared vocabulary, keep the terms in the SDD glossary and the entity meanings here.

### Section by section

- **Scope and status.** Lead with scope and the questions the model answers. Name the system or domain, the stores covered and the revision, and state what is excluded. A model that tries to cover every store at once explains none.
- **Entities and relationships.** Define each entity in domain terms before naming columns; a table named `record` with no meaning is not a model. State granularity: what one record represents. Ambiguous granularity causes duplicate and aggregation errors later. Describe relationships as rules: "An account has many users; a user belongs to exactly one account" is testable, an unlabeled crow's foot is not. Give a short text explanation of the important relationships so a diagram is not the only authority.
- **Identity and keys.** Separate identity from attributes. Say how an entity is recognized, what must be unique and how duplicates are detected or merged. Identify references whose stability matters across changes.
- **Ownership and tenancy.** Name the owner of each consequential record or aggregate, the boundary that isolates tenants, what a shared or cross-tenant read means and who may write across it. Do not leave tenancy as an implied application rule.
- **Lifecycle.** Describe creation, meaningful state transitions, correction, archival, deletion and restoration. State deletion and correction semantics before choosing keys and references: soft delete, history, anonymization and hard delete are different promises. Where the transitions are rich, link a [state machine](state-machine.md).
- **Invariants.** List facts that must remain true after any accepted operation, including concurrent ones. Name the durable constraint or coordinating behavior that enforces each. Distinguish a durable constraint from an application rule that spans operations or external systems, and explain how a partial failure is detected and recovered.
- **Consistency.** Tie consistency boundaries to business operations. State which changes must commit together and whether a conflict is rejected, retried or merged. Treat replicas, caches, search indexes and analytics copies as derived until their authority and refresh contract are stated.
- **Retention, access and deletion.** Give periods and their reasons, access rules and the export and deletion path across primary, derived and backup stores. Note legal or contractual constraints without inventing approval.
- **Compatibility and evolution.** Describe the change as readers and writers experience it. A schema change that compiles is not necessarily compatible. Separate structural change, conversion and cleanup; state validation, completion and the handling of rejected or ambiguous data. A code rollback does not reverse a data change.
- **Evidence and open decisions.** Link the schema, migrations, constraints, tests or observed data at a named revision. List unresolved ownership, lifecycle or compatibility choices with their owners. Do not claim enforcement from an ERD alone.

Record units, precision, time semantics and the meaning of absent or null values where they change behavior.

### Common failures

- a table or column inventory with no entity meaning or ownership;
- an entity-relationship diagram with no text equivalent or relationship rules;
- physical types, indexes and engine mechanics presented as the logical model;
- every entity owned by "the database" or "the backend";
- no tenant boundary, or a tenancy rule that exists only in application code;
- ambiguous identity, so duplicates are discovered after the fact;
- no lifecycle, so deletion, correction and archival are undefined;
- invariants listed but not tied to an enforcement point;
- consistency assumed because two writes happen near each other;
- derived stores treated as authoritative;
- retention and deletion omitted, or backup copies forgotten;
- compatibility argued from schema shape while meaning, defaults or nullability changed;
- a proposed model labeled current, or a migration claimed as complete without evidence;
- no revision, owner or open decisions.

## Readiness checks

Read the model as an implementer, a data owner and an operator. Use the [cold-reader test](../quality-bar.md#3-reader-sufficiency).

- Can you explain each entity and relationship without opening the schema?
- Is ownership, tenancy and access explicit for every consequential record?
- Are identity, uniqueness and duplicate handling unambiguous?
- Does every invariant name where it is enforced and what happens when it is violated?
- Are consistency boundaries tied to real business operations, including concurrency and partial failure?
- Are lifecycle, retention, export and deletion complete, including derived stores and backups?
- Is the compatibility story about readers and writers, not just columns?
- Is current versus proposed state clear, and are the evidence and open decisions linked?
- Does the model agree with the schema, migrations and observed data at the named revision?

A consistent diagram can still misstate ownership or enforcement. Report model accuracy and diagram rendering as separate limitations.

## Handoff

The design, implementation and operations readers need entity meanings, relationships, ownership and tenancy, identity, lifecycle, invariants, consistency boundaries, retention, compatibility approach and open decisions. Link the physical schema and migrations at a named revision rather than copying them. Operations needs the retention, access, deletion and restoration behavior that affects running the system. When a proposed model is accepted but not implemented, keep it visibly proposed and reconcile it after the migration lands. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Invoicing data model

## Scope and status
Invoicing API database at a1b2c3d. Current, except "Reminder" (proposed,
ECR-42). Out of scope: analytics warehouse.

## Entities and relationships
- Tenant: one customer organization. Owns all other records.
- Invoice: one issued or draft bill to one customer. A tenant has many
  invoices; an invoice belongs to exactly one tenant and one customer.
- Payment: one settlement attempt. An invoice has zero or more payments.

## Identity and keys
Invoice number is unique per tenant and never reused, including after deletion.

## Invariants
Totals of an issued invoice never change (SRS-Q3). Enforced by a database
trigger on `invoice_line`; corrections create a credit note.

## Retention, access and deletion
Issued invoices kept 10 years (tax law); drafts deleted after 90 days idle.
Backups expire after 35 days.

## Evidence and open decisions
`db/migrations/0012_invoice_lock.sql`, test `invoice_lock.spec.ts`.
Open: whether payments from a merged tenant move or stay (owner: billing lead).
```
