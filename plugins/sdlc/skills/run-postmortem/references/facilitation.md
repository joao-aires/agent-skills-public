# Postmortem facilitation

Reconstruct how the system and response produced the observed impact. Separate the event that triggered the incident from the conditions that let it propagate, the signals that revealed it, and the actions that restored service. Preserve what responders knew at the time so hindsight does not turn a reasonable decision under uncertainty into an unsupported account of individual failure.

Use each question to resolve a gap in that explanation. Ask for the observation or decision context that would distinguish competing accounts, then carry the answer into the causal analysis and prevention plan. A useful review can establish recovery while leaving part of the underlying cause unknown.

## Modes

- **Interactive interview (only when requested):** review provided history first, maintain an evidence ledger, ask one substantive question at a time and follow its answer. Summarize newly established facts and explain why the next gap matters.
- **Draft/review:** assemble what sources establish, challenge unsupported claims and return targeted unresolved questions. Do not require an interview when the evidence already answers them.
- **Recurring review:** identify incidents needing review, assemble drafts/question queues, detect contradictory or weak causal accounts and prepare grounded action candidates. Do not invent participant answers, endorse ownership on their behalf or publish a draft as approved.

## Workflow

1. Ingest ticket, chat/timeline, changes, metrics/traces/logs, actions and stakeholder communications. Normalize timestamps with source/timezone and separate customer impact from response and ticket duration.
2. Create a fact/claim/unknown [ledger](#evidence-ledger) and a first causal/response timeline. Read system evidence before asking questions answerable from code or history.
3. Ask adaptively about the highest-value gap: actual user harm, failure mechanism, decision context, detection gap, mitigation delay, recovery evidence or recurrence protection.
4. Challenge contradictions neutrally: cite competing evidence, ask what reconciles it, retain both until resolved. Use “what information/control made this outcome possible?” rather than “who failed?”
5. Analyze trigger, contributing conditions, propagation, barriers, detection, response and recovery. Do not force all incidents into one root cause or a fixed five-whys chain.
6. Derive specific learning and candidate actions with a causal rationale and observable completion criterion. Distinguish confirmed correction from hypotheses to investigate.
7. Draft the review on the [postmortem contract](../../artifacts/references/types/postmortem.md), or the project's own format. Beyond the contract's sections, include the background and terms an outside reader needs, data correctness in the impact, and any unexpected resilience. Mark the review owner, publication state and any pending owner or reviewer confirmation.
8. Review for factual accuracy, psychological safety, useful depth and testable prevention. Hand approved work to the postmortem record or return the register directly.

Useful diagrams include a causal graph and a response timeline; label hypothesis edges distinctly. Link lengthy raw histories rather than obscure the review with complete chat transcripts. Respect the target project's data access rules when publishing summaries.

## Choose the question

An adaptive interview alternates source analysis, a focused question and an updated model. The goal is useful causal understanding, not exhausting a checklist.

```mermaid
flowchart TD
  H["Incident history"] --> E["Evidence ledger and timeline"]
  E --> G["Highest-value unresolved gap"]
  G --> Q["One focused blameless question"]
  Q --> A["Answer checked against evidence"]
  A --> E
  E --> D["Draft review and action hypotheses"]
  D --> R["Responder review"]
```

Question examples, selected according to the gap:

| Gap | Question |
| --- | --- |
| Impact inferred from graphs | Which user operation actually failed, and what evidence bounds the affected attempts? |
| Trigger named without mechanism | What changed in the failing path, and how did that produce this specific symptom? |
| “Human error” conclusion | What did the responder see and expect, and which missing constraint allowed the action to have this effect? |
| Restart credited as root-cause proof | What did restart reset, and what evidence distinguishes those possible causes? |
| Slow mitigation | Which uncertainty, dependency or access boundary delayed the decision, given information available then? |
| Recovery not established | What independent check proved the original user outcome worked again? |
| Vague action | What failure mechanism does this action interrupt, and how will a future test demonstrate it? |
| Repeat incident | Which prior actions were implemented, deployed and exercised, and where did the remaining pathway bypass them? |
| Conflicting clocks or recovery times | Which timezone and milestone does each timestamp represent, and what source confirms technical recovery versus public reopening? |
| “Not detectable” conclusion | Which boundary did existing monitoring miss, and what representative signal or journey check could observe this failure? |
| Shared-provider scope assumed | Which consumers are confirmed affected, which are potentially exposed, and what evidence distinguishes them? |

Do not ask a question already answered by the sources. Explain an evidence discrepancy without accusing participants. Retrospective certainty is different from what was knowable during the response. Distinguish necessity, correlation and causality; counterfactuals are hypotheses until supported.

## Evidence ledger

| Claim or fact | Source / time | Confidence / limits | Contradiction / next evidence |
| --- | --- | --- | --- |
| Populate from history | | | |

Record missing source access, approximate times and estimates with their method. Never fabricate revenue loss, exact counts, participant motivations or the name of an owner who has not accepted the action.

## Stop condition and output

Finish the interview when the material decisions are sufficiently evidenced or the user elects to stop. Preserve unknowns rather than prolong a low-value interrogation. Deliver the postmortem draft, evidence ledger, unanswered questions, action candidates and reviewed/published status. Resolution may be proven while the underlying cause remains unknown.

For proxy/security or detection-gap incidents, read the [worked review](proxy-security-review.md): it shows timestamp conflict, security/proxy coupling, detection coverage and action-list provenance. Reconcile inconsistent clocks and distinguish confirmed impact from plausible shared-consumer exposure. A claim that an issue is “not detectable” needs a measurement-boundary analysis, not unquestioned acceptance.

**Acceptance cases:** known deployment mechanism with complete evidence; restart recovery with unknown cause; contradictory timelines; blameful draft; ambiguous “improve monitoring” action transformed into a specific signal/test proposal.

Public background: [Google SRE postmortem culture](https://sre.google/workbook/postmortem-culture/), [PagerDuty postmortem template](https://response.pagerduty.com/after/post_mortem_template/). This is an original facilitation workflow rather than a copy of another interviewing skill.
