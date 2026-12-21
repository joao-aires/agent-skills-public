# Review findings: the shape of a finding

This reference gives every review finding one shape, and every review one closing limit. Read it when a code review, artifact assurance, a verification pass or an artifact's readiness check produces findings. It adds a contract to the existing review axes.

## The four parts

Every finding answers four questions. A finding that omits one is not ready to report.

| Part | Question | What good looks like |
| --- | --- | --- |
| **What** | What does the code or artifact do now? | A concrete behavior, location and, where useful, the path that reaches it. Not "this is bad". |
| **Problem** | What goes wrong, for whom, under what conditions? | The failing case, the affected user or system, and the evidence that makes it real. Say when it is suspected rather than observed. |
| **Fix** | What is the smallest correct change? | The change that addresses the cause without widening scope. Name alternatives only when the choice is consequential. |
| **If we skip it** | What happens if this ships unchanged? | The consequence, its likelihood or trigger, and who owns the decision to accept it. |

The [finding](ports/README.md#finding) record in the evidence block port defines the fields, and `not_checked` in the [evidence block](ports/README.md#evidence-block) carries the limits below. This reference explains what each part must contain. Keep severity and location as the finding's envelope. [Implement](../../implement/SKILL.md#review-before-pushing) asks for severity, location, impact and fix; this contract explains what "impact" and "fix" must contain. Follow the repository's existing severity labels rather than inventing another scale.

## Close with what was not checked

A review is a claim about a surface, not about the whole system. End every review with a **Not checked** section: the paths, clients, environments, tests, data or questions the review did not cover and why.

"Not checked" is not a finding and not a fifth severity. It is the limit on the review's evidence. Examples:

- The failure path was read but not exercised because the fixture has no failing dependency.
- The change was reviewed against one client because the others were unavailable.
- Generated output was inspected, not installed in a marketplace.
- Migration behavior was not checked because no previous revision was available.

If a missing check could hide a release-blocking problem, say so explicitly and ask for the check rather than implying the review covered it.

## How it composes with the review axes

| Concern | Owner | How findings arrive |
| --- | --- | --- |
| Code-diff standards | [review](../../review/SKILL.md) | Standards findings, each in the four-part shape |
| Code-diff spec | [review](../../review/SKILL.md) | Spec findings, each in the four-part shape |
| Verification evidence and gaps | [test](../../test/SKILL.md) | Missing or weak evidence, stated as a gap and its consequence |
| Requirements documents | [analyze](../../analyze/SKILL.md) | Requirement gaps and conflicts, in the same shape |
| Design records | [design](../../design/SKILL.md) | Design review findings, in the same shape |
| Cross-artifact convergence | [Artifact assurance](../../artifacts/references/assurance.md) | Contradictions, stale claims and missing handoffs |
| Shared artifact properties | [Quality bar](../../artifacts/references/quality-bar.md) | Broken links, unsupported claims and incomplete records |
| Artifact-specific questions | The readiness checks in the artifact's type reference | Findings in the same shape |

Keep the axes separate. Do not merge or rerank findings across them: the separation is what stops a standards preference from suppressing a spec defect. Run both axes in one review context by default; split them only when the client supports parallel contexts and the diff is large enough to justify it. Say which happened.

The [review](../../review/SKILL.md) activity owns the stopping point for a code review: findings only. Posting comments, editing source, merging and deploying need their own authority. A finding is an argument, not authority over an accepted decision; the implementer decides validity and makes the fix.

## Template

```markdown
### [severity] Short title

- **What:** The current behavior, with file and line or artifact section.
- **Problem:** The failing case, affected user or system, and the evidence.
- **Fix:** The smallest correct change.
- **If we skip it:** The consequence, trigger and decision owner.

**Not checked:** What this review did not cover, and why.
```

## Common failures

- **A preference dressed as a defect.** If the repository has no standard and the behavior is defensible, raise it as a suggestion with its trade-off, not as a must-fix.
- **A fix larger than the problem.** Proposing a rewrite for a local defect hides the defect and expands the review.
- **A consequence with no trigger.** "Could cause problems later" is not a risk statement. Name the condition and the owner.
- **A silent gap.** Ending without "Not checked" implies coverage the review did not have.
- **Reranking across axes.** A severe standards finding does not cancel a spec finding; report both.

When a finding changes an accepted decision, reopen the decision rather than editing the artifact to match the reviewer. When it is valid, fix it and link the evidence; when it is wrong, reply with the evidence and leave the code alone.
