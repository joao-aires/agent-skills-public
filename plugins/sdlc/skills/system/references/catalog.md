# Activity catalog: choose the work and its stopping point

An activity is a requested engagement. This catalog covers the **sdlc bundle**; use it to choose the activity whose **default result and stopping point** match the request. The linked skill is the activity method; supporting methods deepen the work but do not change the stopping point.

The complete list of skills across every plugin, generated from metadata, is in the repository [reference](https://github.com/joao-aires/agent-skills-public/blob/main/docs/reference.md#skills). This page adds the curated stopping point and output columns for the sdlc bundle.

## Core activities

| Activity | Use when | Default result | Stopping point | Artifacts | Supporting methods |
| --- | --- | --- | --- | --- | --- |
| [intake](../../intake/SKILL.md) | Any request arrives, from a bug report to a new product idea, or someone asks whether a ticket is ready | Work type, mode, risk tier and route; a deduplicated, shaped ticket | One outcome: ready, needs-clarification, escalate-to-product, deferred or rejected with a reason code; no analysis or code | Issue or tracker ticket | [product-direction](../../product-direction/SKILL.md), [issue reference](../../artifacts/references/types/issue.md) |
| [setup](../../setup/SKILL.md) | New project foundations or existing-project adoption | Working context, commands, foundations and artifact home map | Before feature implementation | README, CONTRIBUTING, artifact home map, ECR workspace pointer | [project-conventions](../../project-conventions/SKILL.md), [artifacts](../../artifacts/SKILL.md), delivery expertise |
| [define](../../define/SKILL.md) | A new product or a large initiative: whether to pursue it, for whom, its outcome, scope, first slice, feasibility and milestone order are open | Decision to proceed, investigate or defer, and the PRD | An accepted PRD, or a proposed one with named open decisions; no milestone plan, requirements, design or code | PRD, feasibility spike as an open decision | [product-direction](../../product-direction/SKILL.md), [research](../../research/SKILL.md), business strategy expertise |
| [plan](../../plan/SKILL.md) | An accepted PRD needs milestones; "are we ready for this milestone?"; a milestone needs tickets | Rough milestones with entry and exit criteria; a readiness answer; slices and tickets in the work-order shape | The requested planning result; no product decision, requirements, design or code | Project plan (milestones, readiness, work breakdown), issues | Feasibility, [software design description reference](../../artifacts/references/types/sdd.md) |
| [analyze](../../analyze/SKILL.md) | A request, ticket or conversation needs testable requirements; elicit mode for uncertain needs, synthesize mode for what was already agreed | Testable requirements and observable acceptance, or decision blockers | Requirements ready for design or implementation | ECR requirements, acceptance, open decisions | [requirements-engineering](../../requirements-engineering/SKILL.md), [domain-modeling](../../domain-modeling/SKILL.md), product/security/operations expertise |
| [design](../../design/SKILL.md) | Consequential UX, contract, AI or architecture choices need options and a decision | Options, linked artifacts and an accepted, limited or blocked design decision before code | Design accepted, limited or blocked; no implementation | Design proposal (ECR §4, RFC or linked record), target views, ADR when independent | [software-architecture](../../software-architecture/SKILL.md), [option set](../../design/references/option-set.md), [design validation](../../design/references/design-validation.md), interface/backend/AI/security expertise |
| [implement](../../implement/SKILL.md) | A ticket or defined change is ready to build | Implemented, reviewed and verified change through the contribution flow | Pushed change, green checks at that revision and every review comment settled | Work products, tests, ECR implementation/verification, PR when authorized | [git-contributions](../../git-contributions/SKILL.md), [test](../../test/SKILL.md), technical/design expertise |
| [review](../../review/SKILL.md) | A branch, pull request or diff needs review, or implementation reaches its review step | Standards and spec findings in the four-part shape, with what was not checked | Findings; no source edits, posting or merge | Review findings in the PR or conversation, ECR verification link | [smell baseline](../../review/references/smell-baseline.md), [security diff review](../../run-security-review/references/security-diff-review.md), [test](../../test/SKILL.md) |
| [test](../../test/SKILL.md) | Evidence for a change or journey is needed; verification and completion evidence | Checks, observations, results and gaps | Claimed behavior verified or precise blocker | ECR verification, test evidence, coverage gaps | installed testing-journey expertise, [testing-resilience](../../testing-resilience/SKILL.md), [property-based testing](../../test/references/property-based.md), stack test guidance |
| [release](../../release/SKILL.md) | Readiness or a named authorized delivery action | Prepared assessment or verified execution | Named release/deployment boundary | Release note, ECR verification, runbook/SLO updates, deployment evidence | Delivery pipeline expertise, [test](../../test/SKILL.md), operations expertise |
| [run-production-readiness-review](../../run-production-readiness-review/SKILL.md) | A service, launch or material change needs a scoped readiness verdict | Evidence-backed readiness verdict or gaps | Ready, ready with limits, or not yet ready | Assurance assessment, ECR/readiness evidence | [release](../../release/SKILL.md) for authorization, [test](../../test/SKILL.md), operations and software-architecture expertise |
| [fix](../../fix/SKILL.md) | A defect needs repair, on the bug or hotfix route | Diagnosed, verified repair and handoff | Repaired behavior and evidence; no unrelated cleanup | Work products, regression tests, ECR/issue/PR evidence | [diagnosing-bugs](../../diagnosing-bugs/SKILL.md), [tdd](../../tdd/SKILL.md), design expertise |
| [run-product-feedback-analysis](../../run-product-feedback-analysis/SKILL.md) | Shipped product behavior or user evidence needs interpretation | Evidence-backed feedback analysis and decision implications | Findings, limits and open questions | [product-feedback-analysis](../../artifacts/references/types/product-feedback-analysis.md) | [define](../../define/SKILL.md), [product-direction](../../product-direction/SKILL.md), [research](../../research/SKILL.md) |
| [run-dependency-maintenance](../../run-dependency-maintenance/SKILL.md) | Dependency or runtime updates and update PRs need review | Per-item compatibility evidence and disposition | Update accepted or precise blocker | Dependency record, work products, checks, PR | Delivery, stack expertise; security findings route to their owners |

## Review a change

[review](../../review/SKILL.md) is the activity for a code change. It reviews the standards and spec axes from an independent context, sets its depth by the risk tier and stops at findings. Review is not testing, and it does not check documents. Other concerns have their own owners:

| Concern | Owner |
| --- | --- |
| Code-diff standards and spec | [review](../../review/SKILL.md) |
| Verification evidence and gaps | [test](../../test/SKILL.md) |
| Requirements documents | [analyze](../../analyze/SKILL.md) |
| Design records | [design](../../design/SKILL.md) |
| Cross-artifact consistency and convergence | [artifact assurance](../../artifacts/references/assurance.md) |
| Artifact-specific review questions | The readiness checks in the artifact's [type reference](../../artifacts/references/types/README.md) |
| Shared artifact properties | [quality bar](../../artifacts/references/quality-bar.md) |

Posting comments, editing source, merging and deploying require their own authority. Report each finding with [review findings](review-findings.md).

## Design modes

Design is one activity with several modes. They are not separate activities or phases.

| Mode | Use when | Output |
| --- | --- | --- |
| Frame | The decision, constraints, components or types are unclear | Bounded question, affected types, current state or greenfield |
| Explore options | A consequential choice has more than one plausible direction | Three or more materially different options with lenses |
| Represent | The options cannot be judged from text alone | Type-appropriate wireframes, mockups, contracts, sequences, state machines or evaluation plans |
| Decide | A direction is supportable or must be blocked, or a conversation already settled a technical design | Design proposal, recommendation, owner, status and revisit trigger |
| Validate | Material uncertainty remains about behavior, feasibility or quality | Validated, limited or blocked evidence |
| Review / hand off | Implementation or another reviewer will depend on the design | Findings, accepted design, seam, open decisions and authority |

Use the modes proportionately. A small local change may need only a short decision and review. Read [engagement state](work-record.md#when-the-work-needs-an-engagement-state) when design threads run in parallel with requirements or implementation.

## Artifact references

Artifact writing guidance is not an activity. Each artifact type has one reference in [artifacts](../../artifacts/SKILL.md) that holds its contract, writing guide, readiness checks and example. The [artifact catalog](../../artifacts/references/catalog.md) lists them. The activity that writes a document reads its reference; the reference names that activity.

## Operate and learn

| Activity | Use when | Default result | Stopping point | Artifacts | Supporting methods |
| --- | --- | --- | --- | --- | --- |
| [run-incident-response](../../run-incident-response/SKILL.md) | Live service impact, degradation or suspected incident | Stabilized service with evidence and handover | Recovered or precise blocker | Incident record, ECR/repair link, follow-ups | [software-architecture](../../software-architecture/SKILL.md), [run-security-maintenance](../../run-security-maintenance/SKILL.md), [runbook reference](../../artifacts/references/types/runbook.md), [fix](../../fix/SKILL.md) |
| [run-security-maintenance](../../run-security-maintenance/SKILL.md) | Credential lifecycle or vulnerability remediation | Verified rotation/revocation or patched targets | Every affected consumer/target verified or dispositioned | Operational system of record, ECR summary | [software-security](../../software-security/SKILL.md), [run-incident-response](../../run-incident-response/SKILL.md) |
| [run-operations-review](../../run-operations-review/SKILL.md) | Recurring operational review | Prioritized findings and bounded actions | Review closed with owners | Operations review, ECR/issue links | [analyze-capacity-cost](../../analyze-capacity-cost/SKILL.md), recovery evidence, security maintenance, [runbook reference](../../artifacts/references/types/runbook.md) |
| [run-postmortem](../../run-postmortem/SKILL.md) | Incident learning and action follow-up | Reviewed postmortem with verified actions | Actions verified or explicitly dispositioned | [Postmortem contract](../../artifacts/references/types/postmortem.md), action tracker | [run-incident-response](../../run-incident-response/SKILL.md), [intake](../../intake/SKILL.md) |
| [run-quality-review](../../run-quality-review/SKILL.md) | What to improve next: technical debt, slow, fragile or inconsistent areas, a performance or resilience review | Evidence-backed work items, each with a quality goal, suggested work type and risk tier | Prioritized work items; no code changes | Work items for `intake`, tracker issues when authorized | [architecture scan](../../run-quality-review/references/architecture-scan.md), [codebase-design](../../codebase-design/SKILL.md), [domain-modeling](../../domain-modeling/SKILL.md) |
| [run-security-review](../../run-security-review/SKILL.md) | Whether code, configuration or data flows are secure; a security concern about existing code | Evidence-backed work items, each with the weakness, threat, suggested work type and risk tier | Prioritized work items and residual risks; no code changes | Work items for `intake`, tracker issues when authorized | [software-security](../../software-security/SKILL.md), [security diff review](../../run-security-review/references/security-diff-review.md) |
| [run-compliance-assessment](../../run-compliance-assessment/SKILL.md) | GDPR, CCPA/CPRA, SOC 2, a DPIA or another scoped compliance question | Applicability, controls mapped to evidence, gaps and a disposition | Assurance assessment recorded; no certification, legal advice or external submission | [Assurance assessment](../../artifacts/references/types/assurance-assessment.md) | [software-security](../../software-security/SKILL.md), [security and privacy design](../../artifacts/references/types/security-and-privacy.md) |

## Assure

Security design is a **method**, not a phase: it attaches to the activity that owns the decision and evidence. A compliance assessment is an activity of its own, listed with the operating activities above.

| Method | Use when | Output |
| --- | --- | --- |
| [software-security](../../software-security/SKILL.md) | Trust boundaries, data flow, privacy, authority placement, authentication, authorization, sessions, federation or machine identity | Security/privacy decisions in ADR/ECR, verification evidence and residual risk |

## Deliver ready tickets

[deliver](../../deliver/SKILL.md) is the workflow that builds a set of ready tickets, usually a milestone `plan` has broken down. It writes no code itself: each ticket runs its own route in a separate context.

| Workflow | Use when | Default result | Stopping point |
| --- | --- | --- | --- |
| [deliver](../../deliver/SKILL.md) | Tickets are ready and someone wants them built: "build milestone M1", "work through the ready tickets" | Each ticket merged into the integration branch or blocked on a recorded decision, with status in the tracker | One integrated review over the milestone's diff, then a question before `release` |

## Explicit workflows

These are named workflows, not default activities. They require an explicit request or a deliberate selection by the user. Upstream names, bodies and native controls are preserved where applicable.

| Workflow | Origin | Use when | Output |
| --- | --- | --- | --- |
| [grill-me](../../grill-me/SKILL.md) | Upstream | The user wants a plan or design stress-tested by interview | Sharpened plan or design |
| [grilling](../../grilling/SKILL.md) | Upstream | The interview technique `grill-me` calls | Questions that expose assumptions |
| [retro](../../retro/SKILL.md) | Local | A coding session needs retrospective learning | Retrospective findings |

## Reading the catalog

- The **activity skill** owns the method and its detailed stopping point.
- The **supporting methods** deepen a concern; they do not silently start another activity.
- The **artifacts** column uses the [artifact catalog](../../artifacts/references/catalog.md) types. Resolve their homes with [artifact homes](../../artifacts/references/homes.md).
- If the request spans several activities, move through them in turn: each stops at its own result and [asks before moving on](transitions.md#ask-before-moving-on) to the next. A new product follows the [greenfield foundation path](work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline).
- Several activities may run as parallel threads, especially requirements and design or frontend and backend design. Use [engagement state](work-record.md#when-the-work-needs-an-engagement-state); report the current focus and do not pretend an inactive thread is finished.
- If the request is for help, explain the matching activity and its result; do not start it.
