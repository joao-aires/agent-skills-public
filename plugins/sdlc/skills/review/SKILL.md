---
name: review
description: >-
  Reviews a code change from a context that did not write it and stops at findings. Use to
  review a branch, pull request or diff, or before merge.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: implementation
  scope: generic
  invocation: both
---

# Review

Review a code change against what was asked and how the project writes code, and stop at findings. Review reads the change; it does not run the verification that [test](../test/SKILL.md) owns, and it does not edit the code.

Read [system](../system/SKILL.md) for scope and authority, and [review findings](../system/references/review-findings.md) for the shape of every finding.

## At a glance

- **First:** name the diff range as the focus and where the findings go, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line, the stack in the diff and the risks its tier names, such as security, data or accessibility. Show the list and load what applies; a reviewer delegate runs this search itself and returns its line; the author's search does not count for review.
- **Produces:** findings on the spec and standards axes, each in the [four-part shape](../system/references/review-findings.md#the-four-parts), with a **Not checked** section, and this step's line under `## Expertise by step`.
- **Stops at:** the findings. No source edits, posting or merge without their own authority.
- **Next:** Inside the implement, test and review loop, findings go back to the `implement` or `fix` skill, and fixes are reviewed again. When nothing blocks, suggest `/release` to the user.

**Search expertise before reviewing.** Run the [expertise search](../system/references/composition.md#search-expertise-per-section) as a step and show its result: each software type the change touches, the stack in the diff and the risks the tier names (security, data, accessibility) are the subjects; for each, list the skills this session offers or "none found", then load what applies. A reviewer delegate runs the same search in its own context.

## Pin the change

1. **Fix the base.** Take the commit, branch, tag or merge base the requester names; if none is named and the change is a branch, use its merge base with the default branch. Confirm the reference resolves and the diff is not empty before going further.
2. **Capture the range once:** the diff from the base to the head and the commit list. Every finding refers to this head revision; a new push invalidates the review for the changed files.

## Find the sources

- **Spec.** Look in this order: the ECR and the SRS IDs it cites, the issue or ticket the commits reference, the pull request description, a path the requester gives. No tracker setup is needed. If there is no spec, say so; the spec axis then reports "no spec available" rather than inventing one.
- **Standards.** The repository's documented rules: `AGENTS.md` or equivalent instructions, `CONTRIBUTING.md`, coding standards, accepted ADRs, and lint or format configuration. Skip what tooling already enforces. Add the [smell baseline](references/smell-baseline.md) as judgement calls that the repository's own standards override.
- **Risk tier.** Use the tier from `intake` when the ticket has one. Otherwise assign it from the [risk tier table](../intake/SKILL.md#risk-tiers) and say so.

## Set the depth by risk tier

| Tier | Review depth |
| --- | --- |
| R0 | Standards axis on the diff; a self-review is acceptable if no other context is available, and is labelled as such |
| R1 | Both axes, from an independent context |
| R2 | Both axes, independent, with callers and consumers of changed contracts traced and the [security diff review](../run-security-review/references/security-diff-review.md) when the change touches access, data or trust |
| R3 | Everything for R2, the security diff review always, and an explicit note that merge needs human approval pinned to this head revision |

A hotfix keeps its tier and is reviewed first, not less: put the repair, its blast radius and its rollback first in the findings, and turn whatever can wait into follow-up work through `intake` rather than a blocker.

## Keep the review independent

The review must come from a context that did not write the change: a delegate dispatched with the diff range, the spec and the standards, or a fresh context the client allows. Rereading your own change, or a second pass in the same context, is not independent; when that is all the host allows, do it, label it "self-review" and say what it cannot catch. Read [dispatch](../system/references/dispatch.md) for starting a review delegate and degrading when the host limits nesting.

Give the reviewer the diff range, the spec or its absence, the standards files, the checks already run and the stopping point. Do not give it the author's reasoning about why the code is right.

## Review along two axes

- **Standards.** Where the diff breaks a documented rule (cite the file and the rule), and which baseline smells appear (name the smell and quote the hunk). Documented breaches can be hard findings; baseline smells are always judgement calls.
- **Spec.** Requirements missing or partly done; behavior nobody asked for; requirements that look implemented but behave wrongly. Quote the requirement ID or spec line for each.

For each software type the change touches, add a pass with that type's concerns, using expertise the [expertise rule](../system/references/composition.md#search-expertise-per-section) finds for it: for a frontend, the user experience against the design specification and prototype (states, accessibility, content, consistency with the design system); for a backend, the contract, authority, data and failure paths against the API specification; for an AI component, prompts, tool authority and evaluation coverage; for a library or CLI, the public surface, compatibility and error behavior. Report each type pass under the axis it belongs to.

Run both in one context by default. Split them into parallel contexts only when the client supports it and the diff is large enough to justify it, and say which happened. Report the axes separately and do not merge or rerank across them: code can follow every standard and do the wrong thing, or do exactly what was asked and break the project's conventions.

Read the changed behavior from caller to result, not only the added lines. A finding is an argument with evidence, not authority over an accepted decision: when it conflicts with one, raise it as a decision request.

## Review the fixes again

A review holds for the head it read. Fixes for its findings make a new head, so review the changed surface again before merge, from a context that did not write the fixes: check that each finding is resolved and read what the fixes touched. Repeat until a round finds nothing blocking. After two rounds on the same finding without new evidence, return a decision request instead. This holds for a ticket's review, for the integrated review and for a late change after either.

## Stopping point

Stop at the findings: one section per axis, with the type passes inside them, each finding in the [four-part shape](../system/references/review-findings.md#the-four-parts), a one-line summary per axis with its worst finding, a **Not checked** section, and the step's line under `## Expertise by step` naming the expertise behind each axis and type pass. Findings without that line are not complete. Do not edit source, push, merge or post comments unless that is separately authorized.

Inside the implement, test and review loop, return the findings to the loop; it asks once the change is verified. A standalone review follows [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show where the findings are, and ask whether to continue with the next step named in [At a glance](#at-a-glance), or `test` when the gaps are in evidence rather than code, or change the review.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For domain depth the change touches, such as interface, API or data design, use installed discipline expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
