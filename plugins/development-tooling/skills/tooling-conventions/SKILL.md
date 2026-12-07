---
name: tooling-conventions
description: >-
  Method for repository tooling: implementing selected GitHub Actions, Docker and Compose,
  local quality tools, telemetry backends and web test drivers, and their compatibility
  details. Applies when the project has chosen one of these tools and a workflow, container,
  lint or test-driver configuration is written or fixed.
user-invocable: false
metadata:
  kind: method
  domain: tooling
  phase: cross-phase
  scope: stack-specific
  invocation: both
  stack: GitHub Actions, Docker, Compose, prek, Gitleaks, Playwright, OpenTelemetry Collector
---

# Implement the selected development tools

Read the accepted toolchain, project commands and versions before changing configuration. This skill supplies implementation choices for matching tools; it does not select an application stack, install services merely to follow a reference or authorize publication. Preserve an existing suitable setup. Use available project, delivery, journey or operations methods for the intended outcome; retain meaningful checks and recovery evidence when those optional skills are absent.

## Choose the relevant reference

| Selected work | Reference |
| --- | --- |
| Code/configuration/secret checks and local hook setup | [Quality tools](references/quality-checks.md) |
| Dockerfiles, image inputs and runtime startup | [Container builds](references/container-builds.md) |
| Compose profiles, isolated local services and diagnostics | [Local environment](references/local-environment.md) |
| Workflow naming, data flow, shell boundaries and execution features | [Workflow authoring](references/workflow-authoring.md) |
| Provider-neutral stages, promotion, gates and recovery around the workflow | [CI/CD pipelines](../ci-cd-pipelines/SKILL.md) |
| GitHub Actions adapters, trust, inputs and concurrency | [Workflow implementation](references/workflow-implementation.md) |
| Choosing shell, script, composite, code or container actions | [Script selection](references/script-selection.md); use [GitHub Actions hardening](../github-actions-hardening/SKILL.md) for security review |
| Chosen registry and release artifact checks | [Artifact defaults](references/artifact-defaults.md) |
| Selected Collector/backend routing and AI evaluation service | [Telemetry backends](references/telemetry-backends.md) |
| Browser/Electron drivers and component workbenches | [Journey drivers](references/journey-drivers.md); use [Playwright CLI](../playwright-cli/SKILL.md) when applicable |
| Scoped fault fixtures or a selected network proxy | [Failure tools](references/failure-tools.md) |

Read only the relevant reference. Language-specific checks, packaging, native drivers and rendered platform resources follow the connections under [Composition](#composition). Use [performance testing](../performance-testing/SKILL.md) for an accepted k6 implementation, rather than imposing k6 on an existing suite. `github-actions-hardening` remains the security specialist for workflow trust boundaries, injection and token scope; this skill owns implementation choices and evidence.

## Verify the actual integration

Connect the selected tool to the project's existing commands and execution environment. Establish its inputs, the configuration it actually reads, the outputs another step consumes, and the status that should stop the workflow. Check differences between local, container and runner execution, especially working directories, network addresses, environment variables and owned data.

Pin compatible tool versions and dependencies, align local/CI command semantics, and validate configuration with its real parser/linter and an appropriate execution boundary. A command that starts successfully still needs a representative execution to show that those pieces agree.

Inspect startup, representative behavior, emitted/received signals, failure status and cleanup where those are the claim. A YAML parse, image build, healthy collector or static component catalogue establishes only that stage.

Preserve credentials, data ownership, partial staging and protected CI trust boundaries. Record authored, locally checked, remotely run and unavailable capabilities separately.

## Composition

- **Stack.** For language-specific checks, packaging and native-platform drivers, use installed stack expertise when it is available.
- **Operations platform.** For rendered Kubernetes resource semantics and the target platform's mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
