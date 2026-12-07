---
name: software-architecture
description: >-
  Method for software architecture: strategic structure and tactical system design derived
  from product outcomes, existing system evidence and operating constraints, covering
  boundaries, components, data ownership, runtime shape, quality attributes, reliability,
  observability and decisions that are expensive to reverse. Applies when the discussion turns
  to boundaries, services or data ownership, monolith or services, integrations, scaling or
  failure behavior, or a new system needs its first structure.
user-invocable: false
metadata:
  kind: method
  domain: design
  phase: design
  scope: generic
  invocation: both
---

# Design the system around the outcome

This is an architecture and tactical system design method, not a UI component library or a visual design system. A product's components, tokens, themes and interaction patterns belong to interface and visual design expertise. This skill decides the structure those surfaces run on: boundaries, components, data flow, runtime shape and the commitments that make future change cheap or expensive.

Read [system](../system/SKILL.md) for scope and stopping point.

## Reading path

| Need | Read |
| --- | --- |
| The two layers, their primary readers and the boundary with technical owners | [Scope](references/scope.md) |
| Strategic structure: boundaries, macro components, NFRs, monolith or services, system interactions and ADRs | [Architecture design](references/architecture-design.md) |
| Concrete blueprint: component behavior, data flow, schema ownership, API boundary, caching, queues, topology | [Tactical design](references/tactical-design.md) |
| Which quality dimensions the change touches, who owns each and what evidence would settle it | [Quality attributes](references/quality-attributes.md) |
| Capacity implied by the design: demand, headroom, saturation and scaling | [Capacity planning](references/capacity-planning.md) |
| Cost drivers, unit economics, attribution and exit cost | [Cost planning](references/cost-planning.md) |
| Signals, SLIs, measurement points and telemetry pipeline boundaries | [Observability and monitoring](references/observability-and-monitoring.md) |

For writing the artifact this activity produces, read [design proposal reference](../artifacts/references/types/design-proposal.md), [C4 view reference](../artifacts/references/types/c4-view.md), [state machine reference](../artifacts/references/types/state-machine.md) for structure, conventions and review.

## Choose the depth

| Layer | Question | Primary readers | Default evidence |
| --- | --- | --- | --- |
| Architecture design | What structure, boundaries and commitments does the outcome require, and what is expensive to reverse? | Architects, tech leads | Proposed C4 context/container, sequence for critical interactions, ADR or design proposal |
| System design | How do the accepted components behave and fit together closely enough to build and operate? | Backend/system engineers, DevOps | Component and sequence views, state machines, data-flow and deployment views, capacity and signal plan |

Both layers are one design method at different depth. Choose the layer by the decision at hand, not by ceremony: an ownership, boundary or failure-domain commitment belongs to architecture; a data flow, cache policy, queue or deployment shape inside accepted boundaries belongs to system design. Start where the decision lives and descend only when the blueprint is needed to judge or implement it. A local change whose boundary is unchanged needs neither layer in full.

Read [scope](references/scope.md) when the depth is ambiguous, when several systems or teams are involved, or before deciding what remains implementation detail for another owner.

## Make decisions the user can assess

### Establish constraints

Start with the journey the system must support and follow the information needed to complete it. Identify who supplies that information, which component owns the durable record, which consumers use it, and which external systems can affect completion. This reveals where trust, consistency and failure need explicit treatment.

Translate quality goals into conditions that influence the design:

- What must remain available when a dependency fails?
- Which data may be lost?
- How quickly does the user need a response?
- Does work continue after the client disconnects?

Include supported clients, offline behavior, synchronization, expected concurrency, budget, deployment environment and the team's operating capabilities where relevant. Distinguish accepted requirements from provisional estimates; unmeasured demand and unknown platform support remain open inputs. For each applicable dimension, note whether the outcome is owned, shared, delegated to a platform/provider or external; a provider SLA does not become our SLO.

Read [quality attributes](references/quality-attributes.md) to find the dimensions a change actually touches, who owns or delegates each, and what evidence would settle it. Then read the applicable dimension reference:

| Dimension | Read |
| --- | --- |
| Reliability, recovery and continuity | [Reliability](references/reliability.md); [disaster recovery](references/reliability-disaster-recovery.md) when a site, region or provider can be lost |
| Latency, throughput, tail behavior, capacity | [Performance](references/performance.md); [capacity planning](references/capacity-planning.md) for the demand, headroom and scaling plan |
| Security and privacy | [Security](references/security.md), a route to the installed methods |
| Modifiability, testability, operability | [Maintainability](references/maintainability.md) |
| Cost consequence of the design | [Cost](references/cost.md); [cost planning](references/cost-planning.md) for unit economics, attribution and exit |
| Compatibility, accessibility, compliance, portability | [Contextual attributes](references/contextual-attributes.md) |
| Whether the outcome is observable and what absence means | [Observability and monitoring](references/observability-and-monitoring.md) |

Requirements own the targets. Design owns the tactics, tradeoffs, delegation and evidence plan; return unresolved targets instead of inventing them.

Use this phase after business/product refinement and before dependent implementation planning. Revisit it when a new feature changes boundaries, persistence, identity, integrations, deployment or important quality attributes. For a small change, a brief assessment of the affected contract can be sufficient. Preserve accepted architecture in existing projects.

Read the product context and repository evidence. Use the [system documentation guide](../artifacts/references/types/sdd.md) for the current system and seek available security/privacy expertise for authority and data flows. Distinguish the current architecture, proposed changes and unresolved assumptions. Ask about missing product/authority decisions; investigate technical facts and make reversible choices within scope.

### Compare plausible options

Compare options that differ in a consequential responsibility, such as where state is owned, when work completes, or who operates a dependency. Explain how each option serves the journey under normal operation and under the failures that matter. Include the cost of deployment, diagnosis and recovery, not only implementation convenience.

For a consequential choice, use the [option set](../design/references/option-set.md): at least three materially different options from different lenses, with a linked artifact appropriate to the affected [software type](../artifacts/references/software-types.md). Record the recommendation and the rejected alternatives in the [design proposal](../artifacts/references/types/design-proposal.md).

Recommend the simplest option that satisfies the accepted constraints. A service split should clarify independent ownership or operation; a queue should have a reason for deferring work and a policy for unfinished work; a cache should have an acceptable freshness and failure behavior. Describe what the chosen option makes easier, what it makes harder, and what evidence would cause the decision to be revisited. A named pattern or popular framework does not establish suitability.

Use [codebase design](../codebase-design/SKILL.md) for interfaces and test seams, and [domain modeling](../domain-modeling/SKILL.md) for complex domain concepts.

### Describe the selected boundaries

Cover the affected design:

- System context, service/client responsibilities, deployment boundaries and critical request/event sequence.
- Contracts, authority checks, persistence/transaction ownership, retries/idempotency, failure/cancellation, compatibility and configuration.
- Test seams, diagnostic signals, artifact/release strategy and recovery.

At architecture depth, state the macro boundary, the major components and their relationships, the hard-to-reverse commitments and the non-functional requirements that shaped them. At tactical depth, state the concrete blueprint: component behavior, data flow, schema ownership, API boundary, caching and queue policy, infrastructure shape, resource allocation and deployment topology. Route the implementation detail of each to the technical owners named in [scope](references/scope.md).

When the boundary joins more than one software type, decide the seam once: contract or data shape, error and denial mapping, auth/tenant boundaries, retry/idempotency, versioning and compatibility. Do not duplicate the seam in each component's design.

Use the matching stack and platform expertise. For new apps/services and boundary-changing work, inspect the canonical implemented-state C4 and critical sequences and produce affected **proposed target** C4 and sequence views in the ECR/RFC engineering workspace. An unchanged local boundary warrants an explicit non-impact disposition. Reconcile application current-state docs after verified implementation, not upon design acceptance. A drawing alone is not a design.

### Account for changes between observation and effect

When work depends on mutable external state, establish what can change and which changes invalidate the proposed operation. Compare revalidation/version checks, transactions, serialization or reconciliation according to the platform and required consistency.

Bind resources through identities appropriate to the operation; a mutable label or position may not identify the originally authorized target. Human edits take precedence where the accepted product promises that behavior, rather than through a universal rule that every manual change wins.

Choose recovery from the effects the system can actually observe and reverse. A transaction, resumable operation, compensation, reconciliation or visible partial result can each fit different boundaries. A generated proposal is not evidence that an effect occurred, and a lost response is not evidence that it did not. Define where completion becomes authoritative and what later work may safely assume. Keep the state representation and recovery mechanism proportionate to that responsibility.

### Include application-specific boundaries

| When the application includes | Make these boundaries explicit |
| --- | --- |
| Desktop or mobile clients | Native shell/client responsibilities versus backend services in the accepted stack. |
| AI capabilities | Model/runtime orchestration, AG-UI interaction transport, A2UI rendering and MCP/ACP integrations; verify actual SDK/protocol and harness capabilities before proposing reuse. |
| Existing-session attachment, concurrent edits or voice interruption | The supported contracts for those operations. |

## Verify consequential technical claims

For a critical dependency or integration, verify a coherent version, required capabilities, interoperability, operating limits and usage terms against current primary sources.

- Distinguish demonstrated support, vendor claims, proposed adapters and unavailable behavior.
- Test uncertain contract boundaries with a bounded authorized spike before committing dependent work.
- Examples, starter kits and protocol labels establish only the capabilities/terms they actually cover; verify the component and intended use separately.

Use supported interfaces and the named disposable target for capability checks, following [integration discovery boundaries](../system/references/authority.md#working-boundaries). A proposed adapter or demo cannot establish access to an existing runtime/session. Carry unresolved support into the alternatives comparison.

## Resolve consequential dependency constraints

Use the shared [consequential finding policy](../system/references/authority.md#consequential-findings) to decide when a finding requires the user and which work depends on it. Architecture evidence should connect actual licensing/distribution terms, security/privacy, reliability, cost and platform support to intended personal, internal or commercial use. Keep these checks proportionate to the critical dependency and changed boundary.

- Where a fact or restriction changes an accepted constraint, present supported alternatives and the concrete decision.
- Continue independent work while dependent work waits.
- Preserve the required user capability when reopening architecture; a different technical solution can satisfy it without silently changing the product or accepting new terms/costs.
- Label evaluation spikes separately from production commitments.

Use service-contract design expertise for service state, authority and consumer contracts inside the chosen boundaries. Use interaction and visual design expertise for experience decisions, and AI contract and evaluation expertise for AI/protocol authority and evaluation. Select technical guidance from the accepted stack and actual inventory; an architecture method does not choose a framework by implication.

## Carry the design into delivery

Keep the consequential decisions in the project's existing architecture note or ADRs, with links to evidence and acceptance. Carry them into the implementation plan, interactions, setup, tests and release process. Avoid duplicating the same architecture across documents. Validate uncertain choices with a bounded spike or contract test before committing dependent work; label prototype behavior and untested claims.

Return a recommended/proposed design, the layer and depth it was decided at, meaningful alternatives, the technical owners for remaining implementation detail, material questions and a useful next increment. Design-only authority does not permit feature edits or deployment. Reassess the affected decision when new evidence arrives; do not force a complete redesign for each feature.

For substantive architecture explanations or current/target views, use evidence-backed architecture explanation expertise. Keep architectural decisions separate from explaining structural, runtime, interface and evidence boundaries; a proposed design is not an implemented system.

## Composition

- **Stack.** For backend, frontend, native-client and AI implementation constraints, use installed stack expertise when it is available.
- **Discipline.** For service contracts, protocol and data design, interaction and visual design, and AI contracts and evaluation inside the chosen boundaries, use installed discipline expertise when it is available.
- **Communication.** For evidence-backed architecture explanations and current or target views, use installed architecture diagramming and technical writing expertise when they are available.
- **Operations platform.** For provider services, infrastructure delivery and cost mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
