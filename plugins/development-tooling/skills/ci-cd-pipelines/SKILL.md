---
name: ci-cd-pipelines
description: >-
  Method for CI/CD delivery: provider-neutral verification, artifact and deployment stages,
  artifact identity and promotion, environment separation, gates, branching and release flow,
  recovery and pipeline evidence. Applies when a pipeline is designed or audited, the
  discussion turns to how a change reaches production, or a gate or promotion step is in
  question.
user-invocable: true
metadata:
  kind: method
  domain: tooling
  phase: deployment
  scope: generic
  invocation: both
---

# Design CI/CD pipelines

A pipeline is the durable contract between a verified source revision, an immutable artifact and the target that serves it. This method owns the provider-neutral shape of that contract: which stage owns which decision, how identities connect, where gates block promotion, and what evidence a completed delivery leaves behind.

It does not own the release decision or a host's implementation. Release and deployment expertise (see [Composition](#composition)) establishes the boundary, authorizes the target action and verifies the outcome. A selected provider's syntax and execution features belong to [tooling conventions](../tooling-conventions/SKILL.md), and workflow security belongs to [GitHub Actions hardening](../github-actions-hardening/SKILL.md). No CI host is required by this method; when none is selected, keep the stage and evidence decisions and record the unresolved target.

## Reading path

| Need | Read |
| --- | --- |
| Stage contracts, gate checklists, promotion and recovery decision tables | [Pipeline design](references/pipeline-design.md) |
| Branching models, release lines, hotfix propagation and migration between models | [Branch to production](references/branch-to-production.md) |
| Selected provider workflow mechanics, adapters and execution features | [Tooling conventions](../tooling-conventions/SKILL.md) |
| GitHub Actions trust boundaries, injection and token scope | [GitHub Actions hardening](../github-actions-hardening/SKILL.md) |
| Release authority, target verification and reporting states, artifact destinations, provenance and release-note contracts | The release and artifact connections under [Composition](#composition) |

Read only the reference that matches the open decision.

## Keep three identities separate

| Stage | Result |
| --- | --- |
| Verification | Evidence about a source revision and its relevant configuration. |
| Release | A versioned artifact whose identity traces to that evidence. |
| Deployment | That artifact, promoted with target configuration, exercising the change and verifying the served outcome. |

Keeping the identities connected lets a failed stage be diagnosed and resumed without rebuilding or republishing an unrelated result. Combine stages for a small application when that stays clearer, but do not collapse artifact identity into the deployment job.

## Decide the durable parts

- **Gates.** Decide what blocks promotion and what is advisory. Run the same meaningful checks locally and in CI, put fast feedback before expensive integration checks, and keep required checks present on every path. A skipped or absent check is not a pass.
- **Artifact identity.** Build once, promote the same immutable artifact or digest, and keep environment configuration out of it. Never overwrite a published identity. A rerun reconciles existing tags, artifacts and target state before resuming.
- **Environment separation.** Distinguish desired configuration from applied state, review the complete effective diff, and bind credentials and protection to the environment rather than the artifact. Serialize writers for shared targets, releases and migrations.
- **Recovery.** Design the rollback or roll-forward route before promotion, retain a usable previous artifact and configuration, and identify schema and data compatibility constraints. Reverting code does not undo data writes or delivered events.
- **Flow.** Distinguish branching, release and deployment contracts. Choose trunk or release branches from isolation and supported-version needs, not team size. Preserve the established model unless migration is requested, and propagate hotfixes to every supported line.

Use [pipeline design](references/pipeline-design.md) for the stable checklists and decision tables behind these choices.

## Bound the implementation

Provider syntax, reusable interfaces, shell steps, matrices, caches and concurrency mechanics belong to [tooling conventions](../tooling-conventions/SKILL.md). Security review of the selected host's trust boundaries belongs to [GitHub Actions hardening](../github-actions-hardening/SKILL.md). Artifact destinations and provenance expectations, and runtime and platform consequences, come from the connections under [Composition](#composition).

An unconfigured target is not a reason to create success-only placeholder jobs. Record the unresolved destination or deployment decision instead of asserting readiness.

## Report distinct evidence

Separate authored, linted, built, released, deployed and outcome-verified states. A workflow file, a YAML parse, a lint pass or a successful job establishes only its own stage; none proves that the target serves the intended revision or that a customer journey completed. Report which gates and recovery paths were actually exercised, the artifact and target identities, and the remaining gaps.

## Composition

- **Stack.** For runtime, build and packaging consequences of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For artifact destinations, provenance and release-note contracts, use installed artifact and documentation expertise when it is available.
- **Operations platform.** For the release decision, target authorization, served-outcome verification and the target platform's mechanics, use installed release and operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
