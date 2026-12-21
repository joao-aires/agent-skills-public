# Cases, measures and comparisons

Use this reference when writing acceptance criteria, choosing cases or comparing candidates. For dataset versions, slices, variance, denominators and gates across a program, read [evaluation program mechanics](evaluation-program.md).

## Make acceptance specific enough to judge

Describe the successful outcome in terms of the task. Identify consequential factual requirements, permitted uncertainty, grounding, failure/refusal behavior and actions the system may take. Separate these properties so a fluent or relevant answer cannot compensate for an unauthorized effect or a materially false claim.

Choose exact assertions for application facts and invariants. Use reference-based or semantic measures when several expressions can satisfy the same result. For a subjective rubric, describe the distinctions the grader needs to make and which evidence it may use. Calibrate a model judge against accepted human assessments, including borderline results and failures, and inspect disagreements before treating its scores as a gate. Keep unresolved subjective acceptance with human review.

Give rare consequential failures explicit acceptance conditions when an average would hide them. Keep representative inputs, expected outcomes/rubrics, dataset revisions and deterministic evaluators under application version control.

Set thresholds before comparing candidates. Where quality targets are not settled, state provisional targets and their uncertainty rather than inventing a product commitment. Do not silently change expected outcomes, rubrics or thresholds while repairing a failed result.

## Build cases that discriminate useful behavior

Select representative user tasks and data slices, then include the variation that could change the result: ambiguity, missing or conflicting evidence, malformed input, provider/tool failure and relevant adversarial conditions. Preserve the inputs separately from expected outcomes and actual execution results. Keep enough context to understand why a case matters, without collecting unnecessary personal data.

Use development cases to inspect and improve the behavior. Retain held-out cases to assess whether the change generalizes beyond the material used to build it. Review synthetic cases for task fit and correctness before using them as evidence. Promote useful observed failures into privacy-preserving regressions, retaining the principle they test rather than copying private content.

## Run a comparison the decision can support

Identify the application, model, prompt, retrieval/context and tool configuration, along with dataset and evaluator revisions. Compare candidates on the same relevant inputs and conditions. Inspect case-level failures and important slices alongside the aggregate so a gain on common easy tasks does not hide a consequential regression.

Retain denominators, sample size and variability. Repeat stochastic cases enough to support the decision; one favorable generation does not establish reliability. Include measured latency and usage/cost where they affect acceptance, labelling estimates and missing values. Inspect execution failures and skipped cases before interpreting quality scores.

Define a useful outcome before calculating efficiency. Include failed and recovery attempts in the resource accounting; reporting latency only for accepted responses can conceal a candidate that fails more often. Keep per-attempt measurements alongside job-level completion and quality. A prompt, model, reasoning setting and response format changed together cannot establish which one caused an improvement or failure. Use paired or interleaved runs where useful, record relevant queue/cache conditions and keep the conclusions proportional to the sample.

Choose measures that expose the task's tradeoffs. Abstaining on every case can appear safe while serving nobody; a fluent response can appear helpful while inventing evidence. Assess the relevant coverage, correctness and usefulness separately, allowing multiple acceptable results when the task permits them. Exact grouping, extraction or retrieval measures belong to the application's evaluation rather than becoming requirements for unrelated AI features.

## Speech evaluation

Select representative languages/dialects, recording devices/conditions, noise, silence and domain vocabulary from the actual product. For Portuguese, include the intended Portuguese variants rather than assuming one dialect represents all speakers. Assess recognition errors and preservation of consequential terms; use word error rate when suitable alongside task usefulness.

Match the observation to the interaction being promised. A fixture transcript cannot establish live recognition quality. Uploaded-audio success cannot establish streaming latency, turn-taking or interruption; those need the actual media/client/provider path and meaningful user-task observations.
