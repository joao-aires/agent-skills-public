# Engineering change record (ECR): the working record of one change

An ECR is the reader-oriented account of one coherent engineering change: why it exists, what it must do, how it is designed and built, and what evidence supports each claim. It is not a commit log, a ticket dump or the current architecture of the application. The standing documents describe the product as a whole; the ECR describes one change and updates the standing documents it affects instead of forking them. By default the ECR lives in the application repository under `docs/changes/`, so it travels in the same pull request as the code and the standing-document edits it lists. A project that keeps a separate engineering workspace records that choice in its artifact home map.

| Field | Value |
| --- | --- |
| Set | Change record: the working record of one change across phases |
| Standard | None; this reference is the shape (seven sections) |
| Answers | What is this change, what must it do, how is it built, and what evidence supports each claim? |
| Absorbs | Change-specific requirements, target design summary, implementation plan, verification evidence, history |
| Default home | Application repository, `docs/changes/<NNNN>-<name>.md`; the engineering workspace when the project's home map says so |
| Status | Per claim: proposed, accepted, implemented, verified, released, superseded |
| Written by | Opened by `intake` as the work record of a feature or improvement, otherwise by `plan` or `analyze` at the first buildable slice of a change, and always when change mode edits a standing document; every activity that works on the change updates its section |

Apply the [quality bar](../quality-bar.md), the shared [presentation guidance](../../SKILL.md#present-outcomes) and resolve the home with [artifact homes](../homes.md). The format is Markdown-like prose with stable headings. No YAML or JSON manifest and no prescribed file tree is required.

## Reader questions

A change participant or reviewer must be able to answer:

1. What is changing, for whom, and why?
2. What is in scope and out of scope?
3. What must be true for the change to be accepted?
4. What was proposed, and which alternatives were rejected?
5. What has actually been built or checked, at which revision?
6. What has been released, and what remains pending?
7. Which decisions were made, by whom, and what remains open?
8. Which standing documents does the change affect, and what update does each need?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of a feature or improvement: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

### Full or compact

Use a **full record** when any of these apply:

- the change crosses components, a boundary, a migration, security or compatibility, or has an external consumer;
- it makes a consequential design choice, or needs coordination with another person or change;
- a non-functional target must be observed (latency, availability, security, cost, accessibility, compliance);
- a user-facing or contract surface needs its behavior settled by design;
- design, test and release will cite requirements by ID.

Use a **compact record** only when all are true: local and reversible; one component; one evident approach; no boundary, migration, security or compatibility change; no new consequential decision; and no cross-change coordination.

```markdown
# <Change>

Route: feature — intake ✓ → analyze ✓ → design ✓ → implement ▸ → test → review → release
Profile: web app (frontend, backend); interface, API; TypeScript, React, PostgreSQL

## Overview
What changes, for whom, why and the current status.

## Change and acceptance
The implemented behavior, preserved behavior, observable acceptance and how each
case will be tested.

## Verification
What ran, at which revision, with what result and what remains unverified.

## Decisions and open items
Any decision made, its owner, what remains open, and the standing documents
affected with the update each needs (or "None affected").

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.

## Expertise by step
One line per route step, `- design: …`, pre-written empty by the step that opened the record and filled by that step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

A compact record is still an ECR. If the change reveals a decision or a boundary, promote it to the full record and reopen the affected sections.

A full ECR has the seven headings below, in this order. Use truthful `Pending`, `Not applicable — reason` or `Blocked — decision/evidence needed` for content not yet established. This keeps the format predictable without presenting future work as finished.

### 1. Overview and lifecycle

- Short title and a discoverable change link or workspace-relative reference.
- Current outcome, scope, key evidence and the next action, with its owner when known.
- Claim status: proposed, accepted, implemented, verified, released and superseded are separate statements. Report which claim has which evidence.
- Links to the parent PRD or project, the relevant roadmap, implementation issues and PRs where they exist. Do not create them to fill a field.

### 2. Problem and scope

- Current observed problem, actor or customer impact, intended outcome, inclusions and exclusions, important existing behavior, feasibility evidence and assumptions.
- Distinguish supplied evidence from hypotheses and approved product direction. Link the PRD for product-wide value or priority; do not copy it.
- Delivery prerequisites when they affect the decision to proceed.
- For an improvement, the quality goal: the characteristic being improved, the baseline measured before the change with how it was measured, and the target, measurable where possible. Link the review finding or signal that raised it.

### 3. Requirements and acceptance

This section owns the requirement ID and acceptance rules for the collection. The [software requirements specification](srs.md) uses the same rules.

- Actors and permitted actions, functional behavior, relevant quality, security and operating constraints, denied, partial and failure paths, and compatibility.
- Named, observable acceptance cases. For each, state the action, the condition, the result a reader can observe and its status. Include the denial or failure path where it affects the promised behavior.
- Planned verification for each acceptance case, written with the requirements and before implementation: the test level, the journey, the data and the environment that will show it. The [test design](../../../test/references/test-design.md) reference covers the choices. It is a plan; the result belongs in section 6 once the check has run.
- Open decisions that block readiness, with their owner. Label material requirements accepted, proposed or unknown.
- A user journey or wireflow when interaction work benefits from it. Do not invent a design mechanism or an arbitrary SLO.

#### When the product has an SRS

When the product has a software requirements specification, the ECR points at SRS requirement IDs instead of restating them. It records only the change-specific deltas: new or changed requirements, each with the SRS update it causes (add, change or supersede) and its status. A new requirement takes the next free ID in the SRS scheme and stays `Proposed` in the ECR until the SRS update is accepted. Acceptance rows cite the SRS IDs directly. When no SRS exists, the ECR holds the requirements itself in the forms below.

#### Areas and kinds

Name the affected areas and the target. An area is where the change lands: a journey, service API, stored data set, integration, background job, CLI surface or model behavior. Derive it from the target's software type, not from a fixed frontend/backend split. List only the applicable dimensions. Where a reader would otherwise wonder, mark an excluded one `Not applicable — reason` instead of adding an empty row.

| Kind | Answers | Fails when |
| --- | --- | --- |
| Functional | What the actor can do, under which conditions, with what observable result and denial path | It is a feature name with no observable result |
| Non-functional | How well the behavior must hold, for which population and conditions, observed how | It states a target with no observation point, or a dimension with no decision |
| Design | What the user-facing or contract surface must show, say or accept | It repeats the implementation shape or copies the design specification |

Design requirements cover user-facing or contract surfaces and stay separate from the implementation requirements they constrain. "The error names the failed item and offers retry" is a design requirement; "retry uses exponential backoff" is implementation. Design settles the first and links the artifact that settles it; the second belongs in solution design.

#### Full form

```markdown
Affected areas: <area>, <area>. Target/PRD: <link or Not applicable — reason>.
SRS: <link and cited IDs, or "No SRS; requirements held here">.

| ID | Area | Requirement | Priority | Status |
| --- | --- | --- | --- | --- |
| FR-<area>-001 | <area> | <actor, trigger, observable result, denial path> | Must / Should / Could | Accepted / Proposed / Open |

| ID | Dimension | Area | Target or tolerance | Conditions | Priority | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NFR-<dimension>-001 | <dimension> | <area> | <target or unresolved decision> | <population, workload, failure> | Must / Should | <benchmark, monitor, probe or Pending> | Accepted / Proposed / Open |

| ID | Surface | Type | Requirement | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| DR-<surface>-001 | <surface> | Functional / Non-functional | <interaction, state, content or contract obligation> | <linked design spec, view, prototype or Pending> | Accepted / Proposed / Open |

| ID | Requirement IDs | Check | Environment / revision | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| AC-001 | FR-<area>-001, NFR-<dimension>-001 | <action and observation> | <environment, target, revision> | Passed / Failed / Not run / Blocked | <path, URL or command> |

| ID | Statement | Owner | Needed by | Status |
| --- | --- | --- | --- | --- |
| DEC-001 / ASM-001 | <decision or assumption> | <owner> | <date or phase> | Open / Resolved / Accepted risk |
```

With an SRS, the FR, NFR and DR tables list only the deltas, with an extra `SRS update` column.

#### Compact form

```markdown
Requirements: R1 <observable behavior>; R2 <failure or denial path>.
Constraints: <only the applicable dimension with its target or tolerance and observation>.
Design: <the user-facing or contract obligation, only when one exists>.
Acceptance: R1 <planned level, data, environment> → <check at environment/revision → result, evidence>; R2 <...>.
Open: DEC-001 <decision>, owner <owner>.
```

#### Requirement IDs

- **Prefixes.** `FR-<area>-###` for functional, `NFR-<dimension>-###` for non-functional, `DR-<surface>-###` for design, `AC-###` for acceptance, `DEC-###` for decisions and `ASM-###` for assumptions. Encode the area, dimension or surface so a reader can see where the requirement applies.
- **Stability.** Once design, tests, tickets or release cite an ID, it is immutable. Do not renumber to match implementation order, and do not reuse a retired number.
- **Supersession.** A changed commitment gets a new ID. Mark the old one superseded and link its replacement. Do not rewrite a requirement to match incomplete code.
- **Compact labels.** A short `R<n>` list is allowed only in a compact record that nothing outside depends on. Promote to prefixed IDs when anything else cites them.

#### Acceptance mapping

Acceptance maps to requirement IDs, not the reverse. Each acceptance row cites the requirement IDs it checks and states the environment, revision, result and evidence. One check may cover several IDs. Evidence can be a test command, CI run, benchmark, monitor, contract probe, journey recording or linked design artifact; link the authority rather than pasting its output. Non-functional evidence names the observation point and window; a passing functional test does not establish a latency or availability target. A requirement with no acceptance case is a gap, not an accepted requirement.

### 4. Solution design

- Existing-system baseline at a source revision, linked to the exact file or commit. Then the proposed system, UX or service behavior.
- Affected software types per component, and which are explicitly not affected. When more than one type is involved, record the seam decision once: error and denial mapping, loading and empty distinctions, pagination, authority, retry and idempotency, and compatibility. See [software types](../software-types.md).
- For a consequential choice, use a [design proposal](design-proposal.md): at least three materially different options, the linked design artifacts the decision needs, trade-offs and failure behavior, a recommendation and a decision owner. Keep it in this section for a normal change, or link an RFC or design record when the audience or views justify it.
- Selected approach, meaningful alternatives, trade-offs, data and authority boundaries, failure and migration consequences.
- Target C4 views and critical sequence or journey diagrams when applicable, with current versus target and status explicit. See the [diagram lifecycle](../diagram-lifecycle.md).
- Use the [catalog](../catalog.md) to decide whether a proposal needs its own [RFC](rfc.md) or an accepted choice needs an [ADR](adr.md). Summarize the rationale and link the fuller record.
- The acceptance or decision owner. A draft proposal cannot silently satisfy an implementation dependency.

### 5. Implementation strategy

- Ordered deliverable increments, affected contracts and components, prerequisites, compatibility and migrations, verification per slice, delivery and rollback, and remaining blockers.
- Link execution issues only if coordination warrants them. No obligatory ticket graph or folder-by-folder plan.
- What is ready to start, what depends on a decision, and what can proceed independently.

### 6. Verification and release

- What was actually exercised, at which revision or target, in which environment, with the exact command or scenario, the observed result and the evidence path.
- For an improvement, the same measurement taken after the change, compared with the baseline and the target in section 2.
- Failed, skipped, unavailable and blocked checks. Test findings returned to implementation, with each repair revision and re-test result. Variance from the proposed design. Material review findings. Remaining risk.
- Documentation reconciliation, including the standing-document updates listed in section 7, and release or readiness versus the actual deployed state.
- Links to CI, review and run evidence and the PR. A green build is not proof of user-visible behavior.
- A CI run, test report or PR check may be the evidence authority. Link it; do not create a Markdown copy unless the project already uses one.

### 7. Decision history and references

- Accepted, rejected and superseded choices, with owner and rationale; outstanding questions and their disposition.
- Links to the canonical PRD, RFC, ADR, diagrams, baseline, issues, PRs and runtime evidence.
- History is a readable set of consequential changes, not an appended activity log.

**Affected standing documents** (required). List each standing document the change affects and the update it needs. A change updates the standing documents it affects; it does not fork them into the ECR. Write "None affected" when that is true.

| Standing document | Update needed | Status |
| --- | --- | --- |
| SRS ([srs.md](srs.md)) | Requirement IDs to add, change or supersede | Pending / Done at <revision> / Not applicable |
| Software design description ([sdd.md](sdd.md)) | Sections or views to change | |
| API specification | Operations, schemas or versions to change | |
| Security and privacy design | Data, boundaries, threats or controls to change | |
| Test plan | Levels, gates or exit criteria to change | |
| UX/UI design specification ([design-spec.md](design-spec.md)) | Flows, screens or states to change | |
| ADRs ([adr.md](adr.md)) | New or superseding decision | |
| Project plan | Milestone, slice or ticket changes | |
| README | Setup, usage or contribution changes | |

List only the documents the product has and the change touches. Note a missing standing document; do not create one to fill the row. Edit the documents in place in the same pull request as the code, and name each edit here, for example "SDD §5.2: added NotificationService between Booking and Email"; the Git diff is the exact change and this table is its readable summary. When a light check of requirements or design finds nothing to change, record "No requirement impact" or "No design impact" so a reviewer sees it was checked.

### Status and evidence

- **Claims are separate.** Proposed, accepted, implemented, verified, released and superseded each need their own evidence. A status never claims more than its evidence.
- **Current state first.** Each section leads with the current state. Dated checkpoints, older attempts and superseded evidence go in a `History` subsection at the end of that section or in section 7. Do not leave an old `Pending` paragraph above a newer `Current result`.
- **Supersession.** Keep a superseded claim traceable, mark it superseded and link its replacement.
- **Past-tense evidence.** "Will verify", "should pass" and "create/read/update will confirm" are plans. Put a planned check in the implementation strategy, or mark it "not yet verified" in section 6 until it runs.
- **Assurance.** Follow [artifact assurance](../assurance.md) for contradictions, source and test convergence, PR alignment and truthfulness limits.

### Sufficiency floor

A section is complete when a reader who was not in the conversation can answer its questions from this document and the linked authorities.

| Section | The reader must be able to answer |
| --- | --- |
| Overview | What is changing, what state is it in, what is the next action, and who owns it? |
| Problem and scope | What is broken or missing today, for whom, and what is deliberately excluded? |
| Requirements | Which affected areas and requirement IDs apply, what observable outcomes will be accepted including denial and failure, how each will be tested, and which are still open? |
| Solution design | What exists today at which revision, what is proposed, what alternatives were rejected and why, and what can fail? |
| Implementation strategy | In what order will this be delivered, what depends on what, and how will each increment be checked? |
| Verification | What command or scenario ran, where, at which revision, what was observed, and what remains unverified? |
| Decisions | What was decided, by whom, why, what is still open, and which standing documents need which update? |

A section that only restates its heading, links elsewhere for its substance, or says "pending" after the activity has been performed is not complete. A compact record can pass and a long record can fail. The test is the answers, not the word count.

## Write it well

**One ECR per coherent change**, not one per task or phase. Keep it compact for a small change and detailed for a consequential one. For a major new system the same headings grow, and separate diagrams, PRDs and RFCs are justified.

**Link, do not copy.** Link the authoritative source: the SRS for standing requirements, the design specification for screens, the PR for the diff, the CI run for evidence. A design requirement states the obligation and links the artifact that settles it.

**Update as the work moves.** Each activity updates its own section at handoff and records deviations from the design with their consequence. Stale sections must not sit above newer evidence. Readiness dispositions and consequential findings go in the relevant section, not in an eighth section.

**When not to create an ECR:**

- A typo, comment, formatting change or dependency bump with no decision or behavior change: use the commit or PR note.
- An unrelated defect found mid-change: create a separate issue or ECR; do not bundle it.
- An agent repairing its own implementation or testing mistake inside the current change: record it in the current ECR's implementation or verification section as a deviation or repair.
- A behavior change that needs durable evidence but no design: use a compact ECR, or the issue and PR plus the actual test evidence.

**Multi-work-package ECRs.** A project-level ECR may cover several work packages. Keep the shared problem, cross-cutting design decisions, batch verification and decision history in the ECR. Give each work package a row with its own issue, observable acceptance, status and evidence:

| Work package | Issue | Observable acceptance | Status | Evidence |
| --- | --- | --- | --- | --- |
| README entry point | [SKILLS-1](https://example.invalid/SKILLS-1) | A library, CLI and app example each produce a runnable quickstart; one contrasting example is verified | Implemented | `repo@<full-sha>` ([commit](https://example.invalid/commit)) |
| Documentation order | [SKILLS-2](https://example.invalid/SKILLS-2) | Common document types have a reader-oriented sequence and one worked example | Verified | `repo@<full-sha>` ([commit](https://example.invalid/commit)) |

The ECR must not replace a work package's requirements with a link to a one-line issue. The issue owns the work and coordination; the ECR owns the cross-cutting account and the batch evidence.

**Relationships.** The PRD owns product-wide value and priority. The SRS owns standing requirements; the ECR cites and changes them. A [design proposal](design-proposal.md) or [RFC](rfc.md) holds a consequential choice; an [ADR](adr.md) keeps an accepted one that must outlive the change. The issue owns pickup and coordination; the PR owns the submitted diff and its review.

**Common failures:**

- seven headings with no answers, or "see issue" and "as discussed" without context;
- a status that claims more than the evidence, or a release claim based on a merge or build;
- a design section with no alternatives or failure behavior;
- verification that lists commands but not results;
- history rewritten to make the change look cleaner than it was;
- requirements tables with headers and no rows, or every row left `TBD`;
- a quality checklist that names dimensions but records no target, decision or omission reason;
- design requirements that copy the design specification instead of stating the obligation and linking it;
- invented numeric targets, owners or regulatory commitments;
- requirements that restate the implementation, or acceptance rows with no requirement IDs or evidence;
- IDs renumbered to match implementation order;
- SRS requirements restated in the ECR instead of cited, or a standing document forked into the ECR instead of updated.

## Readiness checks

Read the ECR as a reviewer who was not in the conversation:

- Can you explain the change and its scope?
- Can you tell which claims are accepted, proposed, implemented, verified and released?
- Does every claim have a revision, target or link?
- Can you name the affected areas and which requirement IDs apply to each?
- If the product has an SRS, does the ECR cite its IDs and list only deltas with the SRS update each causes?
- Does every accepted requirement have an acceptance row, and every open one a decision owner?
- Do design requirements link the artifact that settles them without duplicating it?
- Do non-functional targets state conditions, observation point and evidence?
- Does the record show which dimensions were excluded and why?
- Are the design and verification evidence sufficient for the risk?
- Are the affected standing documents listed with the update each needs, and are completed updates linked?
- Are open decisions and owners visible?

## Handoff

The next phase needs the current outcome, accepted decisions, evidence and open items. A handoff may be assembled from this record and linked artifacts: a design specification or C4 view for design, a PR or test evidence for verification, a runbook for operations. Link the authority; do not copy it into the ECR. See [handoff](../../../system/references/handoff.md) for the phase matrix and the rule that a handoff is content, not a document.

The table below is the ECR's handoff view.

| Completed activity | ECR content required before describing it as ready |
| --- | --- |
| Planning | Desired outcome, scope, feasibility, relevant prerequisites and the next action or decision are clear or linked |
| Analyze | Outcome, affected areas, requirement IDs across applicable dimensions (cited from the SRS where one exists), observable acceptance and open decision owners are sufficient for design |
| Design | Proposed target, affected software types and the seam are understood; material alternatives and linked design artifacts are resolved or blocked; the baseline revision is linked; affected standing documents are listed |
| Implementation preparation | Dependency-ordered increments reference accepted requirements and design; verification, migration and rollback are covered |
| Implement | Actual change revision, deviations, standing-document edits and checks are reported |
| Test/review | Observations and findings are tied to the checked revision; untested claims are not promoted |
| Release | Actual artifact and target, gates, recovery, and promotion or verification status are stated precisely |
| Maintenance | Findings, incidents, signals and remediation are linked to affected requirements and decisions as needed |

Entry points may stop earlier; no task automatically authorizes later phases. The reader must be able to tell what is pending.

## Example

### Compact but complete (small bug)

The seven headings can carry a small change without padding.

> **1. Overview and lifecycle.** Rapid language changes can persist an older selection. Implemented and verified locally at `app@<full-sha>` ([commit](https://example.invalid/app/commit)); release pending. Next action: review the local commit. Owner: feature author.
>
> **2. Problem and scope.** At baseline `app@<full-sha>` ([commit](https://example.invalid/base)), the preference writer completes out of order, so a slower earlier write can overwrite a newer selection. In scope: the last valid selection persists across reload. Out of scope: cross-device sync and server-side preferences. Evidence: the failing regression is linked below.
>
> **3. Requirements and acceptance.** No SRS; requirements held here. R1: select B, wait for the save, reload; B is selected. R2: select B then C quickly, reload; C is selected. R3: a rejected save leaves the previous selection intact. R1–R3 accepted; failed-save user feedback remains open with the product owner.
>
> **4. Solution design.** Baseline: the existing state owner writes asynchronously at `app@<full-sha>` ([file](https://example.invalid/app/blob)). Proposed: a monotonic revision guard that applies only the newest completed write. Alternative: debounce, rejected because it still permits out-of-order completion. No architecture, data-ownership or journey change; no C4, sequence or ADR is required.
>
> **5. Implementation strategy.** Add failing regressions for R2 and R3; implement the revision guard in the existing state owner; run the full suite; commit. No migration, compatibility or rollout step.
>
> **6. Verification and release.** Revision: `app@<full-sha>` ([commit](https://example.invalid/app/commit)). Environment: macOS 15, Node 22.16.0. `npm test -- language-preference` → 12 passed, 0 failed. Before the fix: 2 failed (R2, R3). Not exercised: real browser quota failure and production telemetry. Release not performed; PR pending. No production claim.
>
> **7. Decision history and references.** 2026-11-13: selected the revision guard over debounce; owner feature author. Rationale: it preserves the last completed write under out-of-order completion. Open: failed-save feedback; product owner. Baseline: [language-preference.ts](https://example.invalid/app/blob). Affected standing documents: none affected.

### Full-form requirement rows

These rows show the kind of content each column expects.

| ID | Area | Requirement | Priority | Status |
| --- | --- | --- | --- | --- |
| FR-export-001 | member export | An authorized member can request an export of their permitted records; a denied member sees no record count or partial file | Must | Accepted |
| FR-export-002 | member export | A permission change after request removes newly unauthorized records from the result | Must | Proposed |

| ID | Dimension | Area | Target or tolerance | Conditions | Priority | Evidence | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NFR-performance-001 | performance | member export | Completion within an agreed dataset band; target unresolved | 10k records, single region | Must | DEC-002, benchmark pending | Open |

| ID | Surface | Type | Requirement | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| DR-export-status-001 | export status | Functional | Status distinguishes queued, running, ready, expired and failed, and states what the member can do next | design spec §3.2 | Accepted |

### Too thin: not acceptable

This record has all seven headings and is still unusable. It is an index of intentions, not an engineering account.

> **1. Overview.** Fixed the language selector bug.
>
> **2. Problem and scope.** See issue #12.
>
> **3. Requirements and acceptance.** As described in the issue.
>
> **4. Solution design.** Implement the fix.
>
> **5. Implementation strategy.** Add tests.
>
> **6. Verification and release.** Tests pass. Pending.
>
> **7. Decision history and references.** `c4718a6`

Why it fails:

- No baseline, actor impact, scope or excluded behavior.
- No named acceptance case, denial path or open decision.
- No design baseline, alternative, trade-off or failure consequence.
- "Tests pass" has no command, environment, revision or result.
- "Pending" sits where a performed activity belongs, with no distinction from the current state.
- A bare SHA is not a link and does not say whether it is public, private or local-only.
