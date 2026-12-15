---
name: artifacts
description: >-
  Shared artifact model: one reference per artifact type with its contract,
  writing guide and example. Standing documents: PRD, software requirements
  specification (SRS), software design description (SDD, arc42) with C4, sequence,
  state-machine and data-model views, API specification (OpenAPI, AsyncAPI,
  GraphQL SDL, MCP schema), security and privacy design with threat analysis, test
  plan, UX/UI design spec, ADRs, project plan, and the developer guide (README and
  CONTRIBUTING). Change records: ECR, issue, pull request, release note. Also
  roadmap, product feedback analysis, research report, RFC, design proposal,
  compatibility matrix, assurance assessment, guide, runbook, incident record and
  postmortem. Owns homes, storage, the quality bar, assurance, the catalog, diagram
  lifecycle and software types. Use it to choose, write, place or check any of
  these documents, or when a discussion produces a topic that needs a home in one.
user-invocable: false
metadata:
  kind: system
  domain: development
  phase: cross-phase
  scope: generic
  invocation: agent
  role: support
---

# Artifacts: one model, one reference per type

An **engineering artifact** is a durable, addressable unit of engineering intent, knowledge, implementation or evidence. PRDs, requirements specifications, design descriptions, API specifications, ADRs, ECRs, issues, PRs, runbooks, READMEs, code and tests are all artifacts.

Artifacts fall into two sets. **Standing documents** describe the product as a whole and stay current. **Change records** describe one change; the ECR is the working record of a change, and a change updates the standing documents it affects. Supporting and operations records sit beside them, and **validation evidence** (a prototype, contract probe, evaluation set or usage examples, one per software type) lets the user judge a design before it is built.

Use [system](../system/SKILL.md) for activity selection. The requested activity sets the stopping point and write authority; this skill decides the artifact's type, content, home and evidence.

## Reading path

| Need | Read |
| --- | --- |
| Choose the type, set and plane | [Artifact catalog](references/catalog.md) |
| Write or check one artifact: contract, guide, readiness checks, example | Its reference in [types](references/types/README.md) |
| Understand the shared model, planes and relations | [Artifact model](references/model.md) |
| Decide which design sections and evidence a frontend, backend, AI or library/CLI component needs | [Software types](references/software-types.md) |
| Resolve where the artifact lives | [Artifact homes](references/homes.md) |
| Store or publish a coordination artifact | [Coordination storage](references/storage/coordination.md) |
| Check that it is sufficient, navigable and readable | [Artifact quality bar](references/quality-bar.md) |
| Check that the artifacts agree and are ready | [Artifact assurance](references/assurance.md) |
| Decide whether it needs a diagram or view | [Diagram lifecycle](references/diagram-lifecycle.md) |
| Know what the next phase needs | [Phase handoff](../system/references/handoff.md), owned by `system` |

Read the type reference before authoring. Resolve the home before creating or moving the artifact. Apply the quality bar to every artifact you create or materially update.

## The core model

- **Artifact type** determines the reference: its contract, guide and example.
- **Set** says whether it is a standing document, a change record, part of a standing document, a supporting record, an operations record or validation evidence.
- **Plane** describes the primary role: intent, coordination, system knowledge, implementation, delivery or entry. It is not a storage location.
- **Software type** describes the component, not the artifact: frontend, backend, AI or library/CLI. It decides which sections and evidence a design needs. Read [software types](references/software-types.md).
- **Home** is where the authoritative copy lives: engineering workspace, application repository, tracker, git provider or operations repository. A type can move homes without changing its reference.
- **Maturity** is per claim: proposed, accepted, implemented, verified, released, superseded, active or retired. Standing documents start proposed and become accepted.
- **Relations** connect artifacts: derives from, informs, decides, proposes, implements, verifies, documents, projects, supersedes, releases, operates.
- **Evidence** backs each claim: source revision, command, test, CI run or runtime observation.

Read [the artifact model](references/model.md) for the fields and planes. Do not infer a home from a plane.

## Maintain the artifacts

1. **Discover** existing artifacts, their authorities, homes and links before creating anything. Read project instructions and the repository artifact home map. Never create an unrelated second authority.
2. **Classify** the artifact type, set and primary plane with the [catalog](references/catalog.md). Do not create a topic document; place a topic in the standard type that owns it.
3. **Resolve the home** with [artifact homes](references/homes.md). Use the established home; if none exists, choose the type default within authorized scope and record a portable pointer.
4. **Read the type reference.** Fill each section to its sufficiency floor, not just its heading. A section that only links elsewhere for its substance is an index, not a record. Find the expertise for each section with the [expertise rule](../system/references/composition.md#search-expertise-per-section), and end the document with the `## Sources and expertise` table the [quality bar](references/quality-bar.md#7-sources-and-expertise) requires.
5. **Apply the [quality bar](references/quality-bar.md)**: self-contained context, explicit maturity and evidence, reader sufficiency, resolvable links, render fidelity and one authority.
6. **Run the readiness checks** in the type reference before marking a document accepted or handing it on, and check the artifact graph with [artifact assurance](references/assurance.md) at handoffs.
7. **Persist and report** the actual home, revision and access. A tool call is not proof that the reader can open the artifact.

For a change, the ECR remains the evolving account and points at standing documents instead of restating them. For repository knowledge, the application repository remains the authority for implemented state. For a work product, language and framework guidance owns the implementation quality; this skill owns its identity, home, relations and evidence.

## The authoritative layers

1. **Standing documents** live in the application repository or the product's documentation home: requirements, design description, decisions, contracts and the README. Distinguish implemented from proposed.
2. **Engineering change record** lives in `docs/changes/` in the application repository by default, or in the engineering workspace the home map names. It is required whenever change mode edits a standing document. It records the intended change, requirement deltas, proposed target views, alternatives, plan, evidence and history.
3. **Coordination and review views** (issues, PRs, project updates) communicate selected facts to their audiences. They do not become divergent copies of the ECR.
4. **Work products** (code, tests, migrations, configuration) implement and verify the change. They are artifacts with their own authority and evidence.

## Present outcomes

Open with the current outcome, the strongest evidence or evidence gap, and the next action or decision with its owner when known. Use short paragraphs for rationale, lists for acceptance and actions, and tables when alternatives share comparison dimensions.

- Write evidence in the past tense. "Will verify" is a plan, not verification.
- Link every commit, PR, issue, page, file and source, or mark it local-only with the repository, revision and worktree.
- Keep the current state first in each section. Put dated checkpoints and superseded evidence in a history subsection.
- Read back the published view and fix formatting, link or diagram defects before claiming persistence.
- Keep one authority per concern. Views link the authority; they do not replace it.

## Review each artifact before handoff

Check claims, decisions, status and evidence against their authoritative sources. Read an issue or PR from its own reader's perspective; apply the [issue-only pickup test](references/types/issue.md#the-issue-only-pickup-test) and the [cold-reader test](references/quality-bar.md#3-reader-sufficiency). For saved artifacts, read back the published result and inspect headings, lists, tables, links and code formatting that matter to the handoff. For diagrams, compare saved and intended source and inspect the rendering for semantic accuracy. Name any limitation that cannot be verified.

## Quality gates, without phase-gate theatre

Every outcome identifies who or what it affects, material choices, their acceptance status, actual evidence and unresolved blockers. Before claiming a complete implementation, compare actual source and test behavior with accepted requirements and the target design, including failure and authorization paths. Before PR readiness, reconcile the cumulative base-to-head diff, reviewer summary and current-head checks.

These are agent-assisted assessments unless wired into an executable gate. Do not invent check results, diagram nodes, file paths, signoffs or SLOs. Link decisions to affected requirements, slices and verification where useful, without a traceability spreadsheet for a small feature. Standardization means consistent fields and statuses, not identical word counts, a file per phase or mandatory approvals. Unperformed phases remain pending. A substantive architecture change expects diagrams and an RFC; a styling fix explains why they do not apply.

## Boundaries

This skill owns artifact types, contracts, status, evidence, home resolution, link navigation and cross-artifact consistency. Domain methods own the subject: requirements engineering, software architecture, operations, security and API contracts. Writing-craft expertise owns reader fit and presentation. [Project conventions](../project-conventions/SKILL.md) owns repository foundations and the artifact home map. The entry point and [Git contributions](../git-contributions/SKILL.md) own authorized publishing.

## Composition

- **Communication.** For reader fit, prose, diagrams and presentation of a document, use installed technical writing and diagramming expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
