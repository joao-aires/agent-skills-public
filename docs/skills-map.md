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
| [analyze](../plugins/sdlc/skills/analyze/SKILL.md) | sdlc | requirements | Activity that turns a request, brief, ticket or conversation into testable requirements with stable IDs and observable acceptance, written to the software requirements specification or the ECR requirements section. Elicit mode draws out uncertain needs, including interviews grounded in project documents and asynchronous questionnaires; synthesize mode turns a conversation or decision that already happened into requirements. Applies when the discussion turns to what a feature must do, who may do what, edge cases, failure behavior, acceptance criteria or quality targets, when a ready ticket still has loose requirements, or when someone asks to write up what was agreed as a spec. |
| [design](../plugins/sdlc/skills/design/SKILL.md) | sdlc | design | Activity that settles a consequential solution before implementation and stops at a recorded design decision: the question, affected components, materially different options, linked artifacts such as screens, contracts, sequences or data models, the tradeoffs and the chosen direction. It covers UI interactions, backend contracts, AI behavior and architecture, and records a design that a conversation already settled. Applies when the discussion turns to how something should work, boundaries, components or data ownership, comparing directions, reviewing a proposal, or an exploratory conversation reaching a technical decision. |
| [fix](../plugins/sdlc/skills/fix/SKILL.md) | sdlc | cross-phase | Investigate and repair reported incorrect software behavior when the user asks for a fix. Compare observed behavior with intent, reproduce the defect, apply a focused repair, verify it and hand off the evidence. Use for local or authorized engineering repair after an incident. |
| [harden](../plugins/sdlc/skills/harden/SKILL.md) | sdlc | cross-phase | Assess and address security/privacy weaknesses in the supplied feature, diff or repository. Use for a scoped hardening task with evidence-backed fixes and verification, preserving accepted architecture and task authority. |
| [implement](../plugins/sdlc/skills/implement/SKILL.md) | sdlc | implementation | Activity that implements one agreed change or ticket in small verified increments and stops at a pushed change with green checks and every review comment settled. It prepares the work inside the ticket, runs checks as it goes, gets an independent review before pushing, watches the pipeline and resolves review comments. Applies when work is ready to build, a ticket is picked up, the discussion turns from what to build to building it, or someone asks to make the change, whether the client offers slash commands and a Git flow or only local files and tests. |
| [improve](../plugins/sdlc/skills/improve/SKILL.md) | sdlc | cross-phase | Assess codebase improvement opportunities or implement a specified improvement objective. Use for architecture, performance, reliability, testability, UX consistency or developer-experience work; bare invocation discovers prioritized evidence-backed opportunities. |
| [intake](../plugins/sdlc/skills/intake/SKILL.md) | sdlc | planning | Activity that decides what happens to an incoming request or ticket before delivery starts. It classifies the request, removes duplicates, checks fit with product direction, applies the Definition of Ready, shapes the ticket's requirements and assigns a risk tier (R0 to R3), and ends at ready, needs-clarification, escalate-to-product, deferred or rejected with a reason code. Applies when a new ticket, issue, bug report or feature request arrives, someone asks whether a ticket is ready to pick up or what to do with it, a backlog needs triage, or a queue hands over work. |
| [plan](../plugins/sdlc/skills/plan/SKILL.md) | sdlc | planning | Activity for delivery planning. It decides whether and what to pursue, defines milestones with entry and exit criteria in the project plan, answers whether a milestone is ready to start (ready, ready with limits or not ready, with what is missing and a recommendation), and breaks a milestone into slices and tickets that cite SRS IDs, design sections and screens. Applies when the discussion turns to what to ship first, scope, feasibility, sequencing, milestones, "are we ready to build this?", breaking work into tickets, the backlog, estimates or a status update. |
| [release](../plugins/sdlc/skills/release/SKILL.md) | sdlc | deployment | Activity that prepares, reviews or verifies an application release or deployment, whether merge-triggered continuous deployment or an explicitly authorized target action, and stops at the readiness assessment or the observed deployment outcome. It drafts the release note from history. Applies when someone asks to prepare or cut a release, write release notes, check readiness to deploy, verify a rollout or roll back; a bare request prepares and reports rather than deploying. |
| [review](../plugins/sdlc/skills/review/SKILL.md) | sdlc | testing | Activity that reviews a code change and stops at findings. It pins the diff, finds the spec and the project's standards, reviews the standards axis and the spec axis separately from a context that did not write the change, and reports each finding with what the code does, the problem, the smallest fix and the consequence of skipping it, plus what was not checked. The risk tier sets the depth. Applies when someone asks to review a branch, pull request, diff or work in progress, asks whether a change does what was asked or is ready to merge, or an implementation reaches its review step. |
| [run-compliance-assessment](../plugins/sdlc/skills/run-compliance-assessment/SKILL.md) | sdlc | cross-phase | Activity that runs a scoped compliance assessment and stops at an assurance assessment: applicability and boundary, controls mapped to owners and evidence, gaps, a disposition and what is not claimed. It covers GDPR, CCPA/CPRA, SOC 2 and SaaS subprocessor, residency, export and deletion evidence, and data protection impact assessments (DPIAs). Applies when someone asks whether a regulation or framework applies, needs a DPIA, prepares for an audit or a customer security questionnaire, or the discussion turns to lawful basis, retention, data subject rights, subprocessors or control evidence. |
| [run-dependency-maintenance](../plugins/sdlc/skills/run-dependency-maintenance/SKILL.md) | sdlc | cross-phase | Run dependency and runtime maintenance: review updates, compatibility, release notes and dependent code paths, and handle dependency-update pull requests with CI evidence. Use for explicit or configured maintenance jobs; auto-merge only under an established eligible-update policy. Not for vulnerability triage or general supply-chain audit. |
| [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md) | sdlc | maintenance | Coordinate and investigate active service incidents using impact-led triage, reversible stabilization, causal evidence, escalation, communication and independent recovery verification. Use for live or authorized unattended response, not readiness exercises, recurring review or durable repair. |
| [run-operations-review](../plugins/sdlc/skills/run-operations-review/SKILL.md) | sdlc | maintenance | Plan and run recurring operational reviews of capacity, artifact retention, backup activity, dependency queues, expiring access, scheduled environments, and runbook ownership. |
| [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md) | sdlc | maintenance | Facilitate and follow up an incident postmortem: reconstruct evidence, analyse causes and response, derive testable learning actions, and verify that the controls actually work. |
| [run-product-feedback-analysis](../plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) | sdlc | cross-phase | Analyze existing user feedback and product usage evidence to evaluate outcomes, identify friction and unmet needs, and inform the next product decision. Use when reviewing a shipped feature, investigating adoption or usability, or prioritizing from available evidence; do not start surveys, contact users or install analytics without a request. |
| [run-production-readiness-review](../plugins/sdlc/skills/run-production-readiness-review/SKILL.md) | sdlc | deployment | Run a scoped production-readiness review of whether a service, launch or material capability change is ready to be depended on. Assess reliability and SLOs, observability and alerts, security and authority, capacity and failure behavior, recovery and rollback, runbooks, on-call and support, and open limits. Do not authorize a release or certify the service. |
| [run-security-maintenance](../plugins/sdlc/skills/run-security-maintenance/SKILL.md) | sdlc | maintenance | Run credential lifecycle and vulnerability remediation operations — inventory, issue, rotate, revoke and retire credentials, and triage, remediate and verify findings across dependencies, images, infrastructure and deployed targets. |
| [setup](../plugins/sdlc/skills/setup/SKILL.md) | sdlc | planning | Establish a new application or adopt an existing repository, discover working commands and accepted constraints, and prepare a useful first slice. Use for explicit project setup or adoption; preserve an existing project layout and tooling. |
| [test](../plugins/sdlc/skills/test/SKILL.md) | sdlc | testing | Select, add, run and review checks; establish completion evidence for a change, journey, component or application. Use as part of implementation or the in-review step, or for an explicit verification request, within the authorized target scope. |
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
| [architecture-diagramming](../plugins/visualization/skills/architecture-diagramming/SKILL.md) | visualization | design | Create or refine responsive, theme-aware HTML architecture diagrams for structural, runtime, data and deployment explanations. Use when a portable HTML diagram is requested or chosen; preserve existing notation and accepted visual direction. |
| [presentation-building](../plugins/visualization/skills/presentation-building/SKILL.md) | visualization | cross-phase | Create or refine portable single-file HTML slide decks, including narrative, visual direction, responsive/fullscreen layout and optional timeline navigation. Use for HTML presentation work; preserve requested formats and existing deck identity. |

## Artifact types

Artifact types are not skills. Each has one reference in `artifacts`; the [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) lists them.

## Full inventory

Run `python scripts/skill_map.py` to regenerate this page and the HTML explorer. The generated HTML is the filterable view; this page is the stable summary.
