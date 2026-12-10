# Skills map

Generated from `SKILL.md` metadata and `agent-depot.json` labels. Open [skills-map.html](skills-map.html) for the filterable explorer.

## The simple model

```mermaid
flowchart LR
  P[Packs / install boundaries] --> S[Skills]
  S --> W[Activities]
  S --> G[Methods]
  S --> C[Artifact references]
  W --> A[Artifacts]
  G --> A
  C --> A
  A --> V[Artifact types]
  D[Dimensions: phase, role, software type, home, evidence] -.-> S
  D -.-> A
```

Two core models, a method layer, three cross-cutting dimensions:

- **Activity** — what work is requested and where it stops.
- **Artifact** — what durable output exists, with authority, home, maturity, relations and evidence.
- **Method** — how to deepen or produce the work. Artifact craft lives in the type references of `artifacts`.
- **Dimensions** — phase, role, software type, home and evidence filter the two core models.

## Counts

139 skills · 21 plugins · 4 packs · 20 domains

| Pack | Skills |
| --- | ---: |
| `technical` | 76 |
| `sdlc` | 40 |
| `product` | 12 |
| `craft` | 11 |

| Kind | Skills |
| --- | ---: |
| `method` | 98 |
| `activity` | 33 |
| `workflow` | 6 |
| `system` | 2 |

## Activities

Every skill with `kind: activity`, derived from metadata. The sdlc bundle's [activity catalog](../plugins/sdlc/skills/system/references/catalog.md) adds curated stopping points and outputs for that bundle; this table is the complete list.

| Activity | Plugin | Phase | Use when |
| --- | --- | --- | --- |
| [analyze](../plugins/sdlc/skills/analyze/SKILL.md) | sdlc | requirements | Activity that turns a request, brief, ticket or conversation into testable requirements with stable IDs and observable acceptance, written to the software requirements specification or the ECR requirements section. Elicit mode draws out uncertain needs through interviews or questionnaires; synthesize mode writes up what was already agreed. Applies when the discussion turns to what a feature must do, who may do what, edge cases, failure behavior, acceptance criteria or quality targets, or a ready ticket still has loose requirements. |
| [design](../plugins/sdlc/skills/design/SKILL.md) | sdlc | design | Activity that settles a consequential solution before implementation and stops at a recorded design decision: the question, affected components, materially different options, linked artifacts such as screens, contracts, sequences or data models, the tradeoffs and the chosen direction. It covers UI interactions, backend contracts, AI behavior and architecture, and records a design that a conversation already settled. Applies when the discussion turns to how something should work, boundaries, components or data ownership, comparing directions, reviewing a proposal, or an exploratory conversation reaching a technical decision. |
| [fix](../plugins/sdlc/skills/fix/SKILL.md) | sdlc | cross-phase | Activity that repairs reported incorrect behavior and stops at a verified source change with its evidence: the intended behavior established, the defect reproduced, a focused repair and the original failure path checked. Applies when someone reports a bug, an error or a regression, behavior differs from what was intended, or an incident needs a durable code repair. |
| [harden](../plugins/sdlc/skills/harden/SKILL.md) | sdlc | cross-phase | Activity that removes or bounds a concrete security or privacy weakness in a feature, diff or repository, and stops at verified remediation or a reported gap. Applies when someone asks to secure or harden something, a change handles credentials, personal data or untrusted input, or a security concern is raised about existing code. |
| [implement](../plugins/sdlc/skills/implement/SKILL.md) | sdlc | implementation | Activity that implements one agreed change or ticket in small verified increments and stops at a pushed change with green checks and every review comment settled. It prepares the work inside the ticket, writes tests with the code, runs the change locally, loops through testing and an independent review before pushing, watches the pipeline and resolves review comments. Applies when work is ready to build, a ticket is picked up, the discussion turns from what to build to building it, or someone asks to make the change. |
| [improve](../plugins/sdlc/skills/improve/SKILL.md) | sdlc | cross-phase | Activity that assesses codebase improvement opportunities or carries out a named improvement, and stops at evidence-backed proposals or the requested verified change. Applies when the discussion turns to architecture, performance, reliability, testability, UX consistency or developer experience, code feels hard to change, or someone asks what to improve next. |
| [intake](../plugins/sdlc/skills/intake/SKILL.md) | sdlc | planning | Activity that decides what happens to an incoming request or ticket before delivery starts. It classifies it, removes duplicates, checks product fit, applies the Definition of Ready, shapes its requirements and assigns a risk tier (R0 to R3), and ends at ready, needs-clarification, escalate-to-product, deferred or rejected with a reason code. Applies when a ticket, issue, bug report or feature request arrives, someone asks whether a ticket is ready, or a backlog needs triage. |
| [plan](../plugins/sdlc/skills/plan/SKILL.md) | sdlc | planning | Activity that plans delivery and stops at a recorded decision, milestone or breakdown: whether and what to pursue, milestones with entry and exit criteria in the project plan, whether a milestone is ready to start, and slices and tickets that cite SRS IDs, design sections and screens. Applies when the discussion turns to what to ship first, scope, sequencing, milestones, "are we ready to build this?", breaking work into tickets, the backlog, estimates or a status update. |
| [release](../plugins/sdlc/skills/release/SKILL.md) | sdlc | deployment | Activity that prepares, reviews or verifies an application release or deployment, whether merge-triggered continuous deployment or an explicitly authorized target action, and stops at the readiness assessment or the observed deployment outcome. It drafts the release note from history. Applies when someone asks to prepare or cut a release, write release notes, check readiness to deploy, verify a rollout or roll back; a bare request prepares and reports rather than deploying. |
| [review](../plugins/sdlc/skills/review/SKILL.md) | sdlc | testing | Activity that reviews a code change from a context that did not write it and stops at findings. It reviews the standards and spec axes separately and reports each finding with what the code does, the problem, the smallest fix and the cost of skipping it, plus what was not checked; the risk tier sets the depth. Applies when someone asks to review a branch, pull request or diff, asks whether a change is ready to merge, or an implementation reaches its review step. |
| [run-compliance-assessment](../plugins/sdlc/skills/run-compliance-assessment/SKILL.md) | sdlc | cross-phase | Activity that runs a scoped compliance assessment and stops at an assurance assessment: applicability and boundary, controls mapped to owners and evidence, gaps, a disposition and what is not claimed. It covers GDPR, CCPA/CPRA, SOC 2 and SaaS subprocessor, residency, export and deletion evidence, and data protection impact assessments (DPIAs). Applies when someone asks whether a regulation or framework applies, needs a DPIA, prepares for an audit or a customer security questionnaire, or the discussion turns to lawful basis, retention, data subject rights, subprocessors or control evidence. |
| [run-dependency-maintenance](../plugins/sdlc/skills/run-dependency-maintenance/SKILL.md) | sdlc | cross-phase | Activity that updates supported dependencies and runtimes within authority and stops at a verified change or a reported blocker, including dependency-update pull requests with CI evidence. Applies when updates are pending, a dependency or runtime reaches end of support, a scheduled maintenance job runs, or someone asks to bump versions. |
| [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md) | sdlc | maintenance | Activity that coordinates an active service incident and stops at a supported mitigation or an explicit handoff: impact-led triage, reversible stabilization, causal evidence, escalation, communication and recovery verification. Applies when a service is down or degraded, users report failures in production, alerts fire, or someone asks for help with an outage. |
| [run-operations-review](../plugins/sdlc/skills/run-operations-review/SKILL.md) | sdlc | maintenance | Activity that runs a recurring operations review and stops at accountable findings or bounded remedies, covering capacity, artifact retention, backups, dependency queues, expiring access, scheduled environments and runbook ownership. Applies when a periodic review is due, the discussion turns to operational drift, expiry or cleanup, or someone asks what needs attention in production. |
| [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md) | sdlc | maintenance | Activity that runs an incident postmortem and stops at supported learning actions with owners and verification criteria: evidence reconstructed, causes and response analysed, and controls checked on the real target. Applies after an incident is mitigated, when someone asks what went wrong or how to prevent it, or postmortem actions need follow-up. |
| [run-product-feedback-analysis](../plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) | sdlc | cross-phase | Activity that turns existing user feedback and usage evidence into a product feedback analysis for a named decision, and stops at recorded findings and their limits. Applies when a shipped feature is reviewed, the discussion turns to adoption, friction, churn or unmet needs, or priorities should come from available evidence. |
| [run-production-readiness-review](../plugins/sdlc/skills/run-production-readiness-review/SKILL.md) | sdlc | deployment | Activity that assesses whether named consumers can depend on a service for a launch, change or resumption, and stops at a readiness decision with evidence and gaps across reliability and SLOs, observability, security, capacity, recovery, runbooks and on-call. Applies when a launch or cutover approaches, someone asks whether a service is production ready, or a new dependency on a service is planned. |
| [run-security-maintenance](../plugins/sdlc/skills/run-security-maintenance/SKILL.md) | sdlc | maintenance | Activity that maintains credentials and vulnerabilities between feature releases and stops at verified remediation or retained residual risk: inventory, issue, rotate, revoke and retire credentials, and triage, remediate and verify findings. Applies when a scanner reports a vulnerability, a secret leaks or expires, a rotation is due, or someone asks about security debt in dependencies, images or infrastructure. |
| [setup](../plugins/sdlc/skills/setup/SKILL.md) | sdlc | planning | Activity that establishes or repairs a project's technical foundations and stops at the requested foundation change with its evidence: working commands, accepted constraints, repository layout, the artifact home map and a useful first slice. Applies when a new repository is started, an existing one is adopted, commands do not work from a clean checkout, or foundations need repair. |
| [test](../plugins/sdlc/skills/test/SKILL.md) | sdlc | testing | Activity that connects a requested outcome to observable acceptance, selects and runs checks that can observe it, and stops at a verification result stating what was established and the remaining gaps. Applies when a change needs tests or completion evidence, someone asks whether something works or is covered, checks fail or flake, or an implementation reaches verification. |
| [build-strategic-roadmap](../plugins/strategy/skills/build-strategic-roadmap/SKILL.md) | strategy | planning | Strategy activity that turns an accepted strategy into a bounded operating period: observable outcomes, strategic initiatives, OKRs, capacity, dependencies, cadence and decision rights. Applies when an accepted strategy needs objectives, initiative priorities, OKRs or a plan for the next period. |
| [define-positioning](../plugins/strategy/skills/define-positioning/SKILL.md) | strategy | design | Strategy activity that decides who the offer is for, what it is compared with, why the customer should switch and why the claim is credible, and returns a positioning argument with proof gaps and exclusions. Applies when the discussion turns to category, differentiation, value proposition, the comparison set or why customers would choose the offer. |
| [design-business-model](../plugins/strategy/skills/design-business-model/SKILL.md) | strategy | design | Strategy activity that decides how the business captures value: who pays, for what outcome, on what metric and packaging, with what unit economics and what makes the position durable. Applies when the conversation turns to pricing, packaging, monetization, margins, the revenue model or whether the economics work. |
| [discover-customers](../plugins/strategy/skills/discover-customers/SKILL.md) | strategy | planning | Strategy activity that establishes how a target customer behaves today, what the status quo costs and where a new choice would fit, and returns the ICP, jobs, status quo and evidence limits. Applies when the conversation turns to who has the problem, what they do now, interviews, workflows or jobs to be done, or when demand and pricing claims rest on an unverified customer. |
| [model-finances](../plugins/strategy/skills/model-finances/SKILL.md) | strategy | planning | Strategy activity that builds a driver-based financial model: revenue drivers, cost structure, unit economics, runway, and conservative, base, upside and strategic-downside scenarios. Applies when the discussion turns to projections, burn, runway, sensitivities or what must be true for the numbers to work. |
| [plan-go-to-market](../plugins/strategy/skills/plan-go-to-market/SKILL.md) | strategy | design | Strategy activity that designs a repeatable route to the chosen customer: motion, channels, launch sequence, growth loop, funnel metrics and a bounded first plan. Applies when the conversation turns to launch, channels, a sales-led or self-serve motion, acquisition, or how buyers will find and adopt the offer. |
| [raise-capital](../plugins/strategy/skills/raise-capital/SKILL.md) | strategy | planning | Strategy activity that prepares a fundraise around a specific milestone: readiness, round size from the cash model, instrument trade-offs, investor pipeline, data room and runway. Applies when the conversation turns to raising money, round size, investors, dilution or whether to fund growth externally. |
| [review-strategy](../plugins/strategy/skills/review-strategy/SKILL.md) | strategy | cross-phase | Strategy activity that re-tests an existing strategy against new evidence and records a continue, narrow, park, pivot or kill verdict. Applies at a scheduled strategy review, when a tripwire fires, when results diverge from the plan, or when someone asks whether the strategy still holds or wants it challenged. |
| [run-market-scan](../plugins/strategy/skills/run-market-scan/SKILL.md) | strategy | planning | Strategy activity that scans a market, segment, competitor set or trend to the depth a decision needs, and returns the strategic implication, decision-relevant competitor profiles and evidence gaps. Applies when the conversation turns to market size, entry, competitors, substitutes, alternatives or what is changing in a market. |
| [set-strategy](../plugins/strategy/skills/set-strategy/SKILL.md) | strategy | planning | Strategy activity that commits to one integrated strategy: it compares at least three materially different options and produces an accepted or explicitly proposed strategy brief with choices, exclusions, economics, falsifiers and opportunity cost. Applies when the discussion turns to what the company should become, where to play and how to win, a choice between directions, or a pivot. |
| [validate-idea](../plugins/strategy/skills/validate-idea/SKILL.md) | strategy | planning | Strategy activity that decides whether a business idea or live thesis deserves more investment. Triage mode challenges the premise and returns go, investigate or stop with an assumption map; experiment mode designs, runs and interprets a test with precommitted bars. Applies when someone asks whether an idea is worth pursuing, the conversation questions a premise or its evidence, or a decisive assumption needs a pilot, interview round or live test. |
| [architecture-diagramming](../plugins/visualization/skills/architecture-diagramming/SKILL.md) | visualization | design | Activity that creates or refines a responsive, theme-aware HTML architecture diagram and stops at a rendered diagram that answers the named question about structure, runtime, data or deployment. Applies when someone asks for an architecture diagram, wants to show how a system fits together, or a document needs a portable diagram. |
| [presentation-building](../plugins/visualization/skills/presentation-building/SKILL.md) | visualization | cross-phase | Activity that creates or refines a portable single-file HTML slide deck and stops at the requested deck with its source and rendering checked, covering narrative, visual direction, layout and optional timeline navigation. Applies when someone asks for slides, a deck or a presentation, or findings need presenting to an audience. |

## Artifact types

Artifact types are not skills. Each has one reference in `artifacts`; the [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) lists them.

## Full inventory

Run `python scripts/skill_map.py` to regenerate this page and the HTML explorer. The generated HTML is the filterable view; this page is the stable summary.
