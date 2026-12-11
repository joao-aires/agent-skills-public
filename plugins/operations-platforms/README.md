# Operations platforms plugin: workload, cluster, cloud and delivery implementation

The `operations-platforms` plugin carries expertise for platforms a project has already selected. Use it when a decision depends on how a specific platform behaves. It does not own generic operations, the cloud service catalogue or the release decision.

## Skills

All six skills are methods. Design, diagnosis, delivery and cost are distinct modes: a rendered manifest is not live state, a synced revision is not a served outcome, and a cost recommendation is not an applied change.

| Skill | Owns | Stops at |
| --- | --- | --- |
| [infra-jvm-optimization](skills/infra-jvm-optimization/SKILL.md) | JVM runtime budget, heap and pools, startup, autoscaling fit | Non-JVM runtimes or capacity purchase |
| [kubernetes-resource-engineering](skills/kubernetes-resource-engineering/SKILL.md) | Workload resources, Helm and Kustomize, probes, security defaults, rendered validation | Cluster provisioning or live incident diagnosis |
| [kubernetes-troubleshooting](skills/kubernetes-troubleshooting/SKILL.md) | Diagnosis from observed state, next action and handover | Manifest redesign or repair outside scope |
| [infra-delivery](skills/infra-delivery/SKILL.md) | IaC, promotion, reconciliation, drift and recovery | Application configuration or release authorization |
| [aws-platform](skills/aws-platform/SKILL.md) | AWS accounts, identity, network, compute, data, cost and continuity | Current prices, quotas or the service catalogue |
| [aks-cost-optimization](skills/aks-cost-optimization/SKILL.md) (acquired) | AKS rightsizing, VPA, autoscaler, spot pools and cost anomalies | Applying changes or GPU cost |

## Optional expertise and fallback

Release, incident command, capacity tradeoffs and security maintenance belong to generic operations and security capabilities; these methods supply platform evidence. Without them, the agent keeps the same evidence standard and reports the decision as open. The AKS skill's router defers to sibling AKS skills (`aks-gpu-inference`, `aks-troubleshooting`, `aks-cluster-setup`) that are not packaged. Use only steps supported by the six packaged `azure-aks-*.md` guides and current Azure documentation.

## Boundaries

A clean plan, merged commit, healthy sync, running task or cost dashboard does not prove that the target serves the intended outcome. Verify cloud and Kubernetes claims against current first-party documentation at use time.

## Authority and optional tools

The package declares no MCP servers and installs no `kubectl`, Helm, Kustomize, cloud CLI or IaC tool. `aws-platform` may use a read-only AWS MCP server when the client provides one. Reading a cluster, applying a manifest, changing an AWS resource or applying an AKS cost change needs scope from the request, the named target and account access.

## Upstream source

`aks-cost-optimization` comes from [Azure/AKS-Skills](https://github.com/Azure/AKS-Skills) at `20bf352` under MIT, with its `UPSTREAM-LICENSE.txt`.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md` and their references. Update the AKS folder only through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots).
