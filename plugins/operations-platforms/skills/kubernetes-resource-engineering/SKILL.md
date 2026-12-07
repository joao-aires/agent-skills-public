---
name: kubernetes-resource-engineering
description: >-
  Method for Kubernetes (K8s) resources: application and infrastructure manifests, Helm
  charts, Kustomize overlays, probes, resource budgets, networking, rollout, controller
  ownership and rendered validation. Applies when design, implementation or operations
  involves Kubernetes objects, or a chart or manifest is written or reviewed.
metadata:
  kind: method
  domain: platform
  phase: cross-phase
  scope: stack-specific
  invocation: both
  stack: Kubernetes, Helm, Kustomize
  version: '1.0'
---

# Kubernetes resource engineering

Establish how Kubernetes resources behave as a connected application in the actual target, and return the reviewed resources or bounded patch to the activity that composes this method. That activity owns the change and the stopping point. Follow selectors, references, ports, identities, configuration and storage from the workload to the objects it depends on. Establish which controller owns desired state and which values each environment overrides. The effective rendered resources are the ones whose behavior needs review.

Assess the lifecycle as well as the shape of each object. Decide how the application starts, becomes ready, accepts traffic, drains and recovers, then check whether probes, rollout settings, resources and dependent jobs support that behavior. A copied base manifest or successful schema check cannot establish those relationships by itself.

## Modes and context

- **Interactive/setup:** discover cluster/version/controller capabilities, workload requirements and local policy; explain tradeoffs and implement resources in the chosen structure.
- **Feature/maintenance:** update workload/config/network/state dependencies and every impacted rendered target while preserving unrelated environments.
- **Recurring review:** render supplied target variants, audit secure-default and semantic drift, prepare bounded patches/tests, and retain exceptions/unknowns as stable findings. Apply/prune/cloud mutations only under assigned target authority.

Establish Deployments/jobs/stateful/infrastructure roles, target namespace, image identity, ports, identities/secrets, storage, dependency flows, availability/resource budget, reconciliation owner and expected deletion behavior. Verify supported API/CRD versions and actual CNI/admission/runtime features. Consult [the resource guide](references/resource-guide.md) for deeper implementation details.

## Workflow

### Define the resource contract

| Concern | Define in the selected manifests/chart structure |
| --- | --- |
| Organization | Coherent common bases/templates, explicit target overrides, stable labels/selectors and typed/documented inputs. Distinguish required decisions from safe defaults. |
| Workload security | Compatible least-privilege identity, pod/container security, immutable images, protected configuration/secrets and narrowly exposed ports. |
| Network | Explicit allowed and denied flows, including DNS, collectors, controllers and external dependencies. |
| Resource and lifecycle | CPU/memory/storage, startup/drain/recovery, probes, rollout, replica capacity, disruption budgets, topology and scaling ownership. |
| Jobs and retained resources | Deadlines/retries/concurrency/timezone, storage retention/reclaim, infrastructure deletion policy and recovery/access paths. |

### Render, check and deliver

1. Render all affected variants with pinned tools. Test selectors/references, substitutions, image/version identity, unresolved placeholders, CRD schema coverage and exceptions. Verify allowed and denied network paths.
2. Run schema/policy checks and authorized target admission/diff. Review deletes, immutable changes, reconciliation dependencies and CRD upgrades separately.
3. Deliver through the existing controller workflow within target authority. Verify readiness, routing, denied boundaries, job/data outcomes and source/live reconciliation. Distinguish local from live validation.


## Completion evidence

Return resource/config/chart changes, target render matrix, security/reliability rationale, tests/schema/policy/admission results and specific exemptions or inaccessible live checks. Use [JVM optimization](../infra-jvm-optimization/SKILL.md) for measured runtime tuning, and the connections under [Composition](#composition) for secret authority and restore design, rather than duplicate their workflows.

## Composition

- **Discipline.** For continuity and disaster-recovery restore design, use installed continuity expertise when it is available.
- **Security and privacy.** For secret authority and credential management, use installed security maintenance expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
