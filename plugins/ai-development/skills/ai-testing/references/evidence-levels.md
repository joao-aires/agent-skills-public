# Evidence levels

Use this reference when choosing which levels to check and stating what each one proves. Begin with the property the application needs to demonstrate and select evidence that can actually observe it. Keep deterministic checks runnable in the application without a hosted service. Cases, datasets, graders and comparisons belong to [AI evaluation](../../ai-evaluation/SKILL.md).

## Evaluate the relevant levels

Derive levels from the architecture and the user's outcome; a simple bounded feature may need only a few. Keep acceptance at each boundary explicit and select technical evaluators only for the accepted implementation.

| Level | Question and evidence | Limit |
| --- | --- | --- |
| Deterministic unit/component | Do schemas, policies, parsers, tool effects, isolation and failure handling satisfy invariants? Use fixtures and exact service-state assertions. | No claim about live model quality |
| Model/retrieval component | Does a prompt, retriever, ranking step or generator meet the intended task and grounding criteria on representative cases? | A strong component can still fail in the composed system |
| Protocol/runtime integration | Can actual compatible peers discover, exchange events, resume state and execute authorized actions correctly? | Self-defined schemas and replay fixtures do not establish interoperability |
| Agent trajectory | Does the sequence of decisions/tools/handoffs reach the right outcome within allowed authority and budgets, including recovery? | Exact tool order is only an invariant when the task requires it |
| Conversation or multimodal interaction | Does the system preserve context, follow corrections, ask useful questions and handle modality/turn-taking constraints? | A simulated user or uploaded recording does not establish live participant or real-time experience |
| End-to-end product journey | Can a user complete the accepted task through the real interface with correct persisted state, access control and understandable failures? | A final answer, trace or aggregate metric alone is insufficient |
| Operating/online quality | Do privacy-approved samples, feedback and incidents reveal drift or regressions after release? | Sampled telemetry is not complete coverage or a substitute for held-out release evidence |

Choose a level to answer a question. Component evaluation helps locate a weakness; the product journey checks whether the composed system serves the user. Protocol evidence establishes exchange with compatible peers; it does not establish that a generated answer is useful. Keep those interpretations in the result so a strong score at one level is not used to conceal a gap at another.

## Keep execution modes explicit

Name the mode each result came from:

- Deterministic fixtures establish how the application handles supplied outcomes, failures and authority conditions. Run cheap checks routinely in CI.
- Recorded outputs establish the behavior of the recorded application run. Scoring them can still require live judge calls.
- Live provider comparisons establish quality under the evaluated configuration and inputs, within the authorized data, credential and cost scope.
- Authorized production samples provide operating evidence for their observed population. Sampling and traffic changes limit comparisons with offline results.

Run bounded quality experiments during behavior changes and broader held-out comparisons for consequential model/prompt/retrieval/tool changes. Avoid requiring every expensive level on every commit. Missing provider or judge access leaves the relevant quality boundary unverified.

## Close the evaluation loop

Classify failures by the part of the system that could explain them before selecting a repair. Compare the changed candidate against the accepted criteria and held-out cases, retaining useful regression evidence. Technical frameworks implement this method; they do not define the product's acceptance or replace deterministic service, protocol, accessibility and persistence checks.

Use execution signals to understand what ran, how it failed and which configuration was active. Use separate evaluation evidence to judge whether the result was correct and useful. Keep their identities linked where helpful without introducing a hosted dataset or observability service as a dependency of domain logic.
