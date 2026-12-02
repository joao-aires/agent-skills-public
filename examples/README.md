# Worked examples

These examples show the shape of the work: a realistic request, the decisions it forces, the artifact it leaves and the evidence that completes it. They are **illustrative**, not recorded model transcripts. The artifacts are shortened composites and the command output is representative; do not read them as benchmark results or as a run against these revisions.

| Example | Entry activity | Artifacts | Owning guidance |
| --- | --- | --- | --- |
| [Idea to ECR](idea-to-ecr.md) | `plan`, then `refine` | Engineering Change Record | [plan](../plugins/sdlc/skills/plan/SKILL.md), [refine](../plugins/sdlc/skills/refine/SKILL.md), [ECR guide](../plugins/sdlc/skills/guide-ecr/SKILL.md) |
| [Accepted design to implementation evidence](design-to-implementation-evidence.md) | `implement` | ECR design and verification sections, tests, pull request | [implement](../plugins/sdlc/skills/implement/SKILL.md), [test](../plugins/sdlc/skills/test/SKILL.md) |
| [Incident to postmortem](incident-to-postmortem.md) | `run-incident-response`, then `run-postmortem` | Incident record, reviewed postmortem, actions | [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md), [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md) |

## How to read them

Each example keeps four things visible:

1. **The request** in roughly the form a user would send.
2. **The decisions** that changed the result, including the ones the agent did not make alone.
3. **The artifact excerpt** that a later reader could act on.
4. **The evidence and gaps**, stated at the revision the work stopped.

The examples deliberately stop at different points. Planning stops before design; implementation stops before merge or deployment; an incident response stops at recovery and hands learning to a postmortem. The [activity catalog](../plugins/sdlc/skills/activity-system/references/catalog.md) owns those stopping points.

For the evidence model behind the excerpts, read [evidence and limits](../docs/evidence.md) and the [evaluation suite](../evals/README.md).
