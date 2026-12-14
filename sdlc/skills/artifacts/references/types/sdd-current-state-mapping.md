# SDD current-state mapping: discovering the implemented system

This companion to the [software design description](sdd.md) covers current-state discovery: how to find out what the system actually does before writing or refreshing its current sections. Read it when `setup`, `run-quality-review` or another activity documents an existing system, or when a recurring review refreshes the SDD against a new revision.

A useful map answers what users do, which components take part, what must work, who owns it and where the evidence lives. A catalogue of repository names does not answer those questions.

## Discover the current system

1. Inventory source entry points, routes, commands, consumers, jobs and visible UI capabilities. Use contracts and handlers, not repository naming alone. Record each component's software type (frontend, backend, AI or library/CLI) and its platform or domain constraints as notes, not separate types.
2. Inspect clients, configuration references, queue or topic bindings, datastore access and dependency contracts. Classify runtime edges separately from build or package dependencies.
3. Derive hosting and target topology from the actual infrastructure and delivery definitions. Resolve rendered overrides where relevant. Use live state as a cross-check; do not assume the desired state is deployed.
4. Identify ownership, operational documentation and signal identities. Record the evidence source, revision and time for each node and edge.
5. Model representative critical journeys from user intent to outcome. Include client-only work, external systems, caches, failures, retries, asynchronous completion and optional or degraded paths.
6. Inspect the canonical context, container and critical sequence or dataflow views at a known application revision. Create or update current-state views in the SDD when they are missing or changed. Keep proposed targets labeled as proposed until reconciliation. Use editable Mermaid or the existing notation at an appropriate depth.
7. Reconcile conflicting documentation, code and live evidence with dates and explicit unresolved decisions. Absence from sampled traces does not prove that no dependency exists.

In practice, start with the README, architecture and contract documents, handlers and client bindings. Check feature and UI flows against backend entry points. Locate deployment, CI and configuration sources and ownership files. Search incident and runbook material for known failure paths. Timestamp live observations and note sources you could not access.

## Evidence model

| Record | Essential fields |
| --- | --- |
| Node | Stable ID, capability, type, owner, source/reference/revision, known deployment targets |
| Runtime edge | Caller, callee, protocol/operation, sync/async, condition, evidence, certainty |
| Journey | User/intent, start/end, required/optional stages, variants, failure/cancel branches, deadline |
| Observation | Actual target/version/time, source and coverage limit |
| Gap | Missing/conflicting fact, impact on downstream analysis, owner/question |

Do not assume manifests exist in exactly one repository. Shared charts, application overlays, platform templates and generated configuration may all contribute. A URL-like value suggests a possible integration; confirm its client, contract and routing before labeling the target as another known service.

## View patterns

```mermaid
flowchart TD
  U["User"] --> WEB["Web application"]
  WEB --> API["Application API"]
  API --> DB[("Durable data")]
  API --> QUEUE["Work queue"]
  QUEUE --> W["Worker"]
  W --> EXT["External provider"]
```

```mermaid
sequenceDiagram
  participant U as User
  participant C as Client
  participant A as API
  participant W as Worker
  U->>C: Request operation
  C->>A: Submit eligible work
  A-->>C: Accepted ID
  A->>W: Asynchronous processing
  W-->>A: Durable completion state
  C->>A: Read completion
  A-->>C: Outcome or pending/error
```

These are illustrative patterns, not inferred facts about the target. Label static dependency, chronological request sequence and asynchronous dataflow distinctly. Diagrams should expose observation gaps and failure boundaries, not only the happy path.

## Keep the map current

For a changed feature, update only the affected map and dependent journeys. A recurring report lists added, removed and changed evidenced edges, stale references and unresolved conflicts. Stable IDs let downstream SLO, runbook and action records survive cosmetic renames.

Keep an abbreviation as written if its expansion is not documented. Ask a focused question or mark it unknown; do not pause unrelated discovery. Read source dates critically: newer prose does not automatically outweigh an older but active implementation, and live telemetry may omit low-volume paths.

**Acceptance cases:** map a system with split infrastructure sources and no live access; distinguish build dependencies from runtime calls; trace a browser-to-third-party path absent from server logs; update a feature map without recreating unrelated documentation.
