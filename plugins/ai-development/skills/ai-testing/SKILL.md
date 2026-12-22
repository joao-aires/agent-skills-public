---
name: ai-testing
description: >-
  AI test levels: what a component, retrieval, agent trajectory, conversation or journey check
  can prove, with exact assertions around non-deterministic output. Use when an LLM feature is
  tested alongside its application code.
metadata:
  kind: method
  domain: ai
  phase: cross-phase
  scope: generic
  invocation: both
user-invocable: false
---

# Test AI behavior at the relevant boundaries

Start from the accepted user task, architecture and consequential failure modes. This method owns the levels an AI feature is checked at, the exact assertions around model output and what each result proves. It does not select an evaluation SDK, require a model for a protocol-only service or authorize live calls and data publication. Reuse sufficient existing criteria and tests rather than restarting evaluation design for every change.

## Reading path

| Need | Read |
| --- | --- |
| Choose levels and state what each one proves | This skill and [evidence levels](references/evidence-levels.md) |
| Write criteria, build cases and datasets, choose or calibrate graders, compare candidates, set gates | [AI evaluation](../ai-evaluation/SKILL.md) |
| Implement selected checks in an evaluation framework, verify application behavior, or read traces | The connections under [Composition](#composition); project telemetry tooling |

## Define acceptance and evidence levels

| Property | Acceptance method |
| --- | --- |
| Deterministic invariants | Assert authorization, resource isolation, schema validity, side effects and recovery in the application, even when a model judge scores the answer highly. |
| Uncertain model quality | Use the criteria, cases and graders defined with [AI evaluation](../ai-evaluation/SKILL.md). |

State provisional thresholds and uncertainty when acceptance is unresolved; do not invent product commitments.

Read [evidence levels](references/evidence-levels.md) when choosing levels. Assess model/retrieval components, protocol/runtime integration, agent trajectories, conversations, multimodal interaction and complete user journeys where the architecture needs them. Use actual compatible peers and persistent service state for integration and outcome claims. A component score, simulated user or recorded output establishes a narrower boundary than a live end-to-end interaction.

## Get cases and graders from evaluation

A bounded feature may need only a handful of cases. [AI evaluation](../ai-evaluation/SKILL.md) owns how they are chosen and graded, at any size: case selection, datasets and holdouts, graders and their calibration, and candidate comparisons. Keep expected results, rubrics and thresholds stable while repairing behavior.

## Implement and run proportionate checks

Seek available expertise for the selected evaluator, test drivers and runtime; without it, use project evidence and primary documentation while retaining the same criteria. A Python evaluator can test a non-Python application. No SDK, hosted dataset service, dashboard or particular record format is required by this method.

Keep cheap deterministic checks routinely runnable.

- Use bounded quality experiments during behavior changes, broader held-out comparisons for consequential model/prompt/retrieval/tool changes and authorized online sampling for operating feedback.
- Define when each level runs and which conditions gate delivery rather than requiring every expensive suite on every commit.
- Protect credentials, evaluation inputs and resulting artifacts in trusted execution contexts.

Report execution failures, skips, missing access and incomplete cases explicitly. Recorded application outputs may still require live judge calls; fixtures, simulated users, live providers and production samples have different permissions and evidence. Do not turn an unavailable judge or unexecuted suite into a pass. A passing evaluation does not replace protocol compatibility, accessibility, authorization or persisted journey checks.

## Close the learning loop

Inspect failures against the agreed criteria and make scoped changes, then rerun affected checks without tuning only to development examples. Turn useful observed failures into privacy-preserving regression cases. Operational telemetry can explain execution and identify candidate cases; scoring usefulness remains a separate activity even when the same platform supports both.

Return the levels checked, the cases used, actual results and unresolved limits at the requested scope. Update the existing verification/decision record as behavior or accepted criteria change. Quality evidence supports a release decision; it does not independently grant permission to deploy or make external changes.

## Composition

- **Stack.** For implementing selected checks in the chosen evaluation framework, use installed stack expertise when it is available.
- **Discipline.** For application behavior, contracts and persisted journeys, use installed verification expertise when it is available.
- **Operations platform.** For traces and execution signals, use installed observability expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
