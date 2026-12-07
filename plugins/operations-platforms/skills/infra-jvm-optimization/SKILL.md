---
name: infra-jvm-optimization
description: >-
  Method for JVM resource optimization: resource efficiency, JVM memory and garbage
  collection, startup and shutdown, autoscaling, scheduling and resilience, measured before
  and after. Applies when a JVM service is set up, changes its resource profile, runs out of
  memory, scales poorly or is due for an optimization review.
metadata:
  kind: method
  domain: platform
  phase: cross-phase
  scope: stack-specific
  invocation: both
  stack: Java, JVM, Kubernetes
  version: '1.0'
---

# Infrastructure and JVM optimization

Establish how the JVM, application concurrency and hosting resources behave as one system, and return the measured options and their evidence to the activity that composes this method. That activity owns the change and the stopping point. Establish where the workload spends time and memory, then form a hypothesis about the limiting resource. A heap setting can change collection behavior without bounding the process's total memory. A replica increase can move pressure to a shared database. Examine the outcome at the user and dependency level as well as the tuned component.

Choose a small experiment that can distinguish the hypothesis from other causes and compare it with the baseline under representative conditions. Optimize cost or throughput subject to user outcomes and stability. A smaller pod or lower heap chart alone is not proof of improvement.

Use JVM flags and ergonomics only for a Java/JVM workload. For Python, Node.js or another runtime, use the connections under [Composition](#composition) and that runtime's current primary documentation. Do not introduce Java or Kubernetes to use this skill.

## Modes and evidence

- **Interactive:** explain the resource budget, bottleneck and experiment options; resolve workload objectives with the user.
- **Setup/feature:** configure and test runtime/infra together, including probes, graceful shutdown, pools and load-sensitive behavior.
- **Recurring review:** audit rendered settings and metrics against the previous baseline, identify inconsistencies, prepare measured bounded changes, and track experiments. Do not auto-promote unbenchmarked collector/resource changes to production.

Discover runtime/JDK version, architecture/libc, container launch flags, application/consumer/job roles, deployment overrides, autoscaler metric semantics, resource limits and normal/peak behavior. Inspect effective rendered configuration rather than only base YAML or comments. Consult [the optimization guide](references/optimization-guide.md) for deeper implementation details.

## Workflow

1. Record objectives and baseline: journey errors/latency, throughput, startup, restarts, GC pauses/CPU, RSS/heap/native memory, throttling, queue/backlog, downstream load and cost per useful work.
2. Locate the bottleneck with failing/healthy replica and node comparisons. Distinguish warmup, sustained load, leaks, mounts/inodes/quotas and external saturation.
3. Build the total memory/CPU/storage budget, including agents, thread stacks, direct buffers, metaspace, code cache, OS overhead and memory-backed volumes.
4. Inspect CPU requests/limits versus JVM processor detection and framework pool sizing. A processor-count flag shapes ergonomics. It does not reserve or enforce CPU.
5. Choose a small experiment: collector, heap strategy, pool/buffer bounds, workload concurrency, requests/limits, scheduling or scaling signal. Explain the workload-specific hypothesis and tradeoffs.
6. Align application and infrastructure. Pair heap, resources and scaling units. Pair startup, readiness and liveness. Pair preStop, application shutdown and pod grace. Pair worker offsets and jobs. Pair topology, PDB and rollout capacity. Decide GitOps and autoscaler ownership.
7. Select tests for the affected lifecycle and performance claim: cold start, representative steady/peak load, long-running soak, dependency slowness, draining or scaling. Monitor user outcome and resource budget together. A bounded configuration assessment can leave execution explicitly outstanding.
8. When promotion is authorized, promote progressively with source/artifact/config identities, rollback triggers and an observation window. Preserve explicit production overrides while lower environments validate changes.
9. Document before/after measurements, regression checks and limits. Retain or revert experiments based on evidence.

## Guard against misleading optimization

- GC choice depends on CPU/heap/pause needs and JDK; Serial/G1/ZGC are not ranked universally.
- Heap caps do not bound process RSS.
- Scaling replicas may worsen database pressure or a memory leak.
- Aggregated external metrics with `AverageValue` need adapter/unit verification.
- Hard spread constraints can leave replicas Pending.

## Completion evidence

Return the effective configuration matrix, bottleneck evidence, resource budget, experiment changes, representative measurements, rollout status and residual risks. If benchmarks/live access are missing, call the result a configuration proposal, not a verified optimization. Coordinate telemetry and user-outcome requirements through the connections under [Composition](#composition) as needed.

## Composition

- **Stack.** For a non-JVM runtime's tuning, use installed stack expertise when it is available.
- **Discipline.** For capacity and demand modeling, use installed capacity expertise when it is available.
- **Operations platform.** For telemetry and reliability objectives, use installed observability and reliability expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
