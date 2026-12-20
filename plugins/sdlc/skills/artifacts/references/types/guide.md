# Guide or tutorial: help a reader complete or learn a task

A **guide** is a how-to that helps a reader complete a bounded task, or a tutorial that teaches a workflow by doing. It is not reference material, an architecture explanation or an ECR. The [repository README](repository-readme.md) links guides from its documentation map; a guide links the reference and design material it depends on rather than repeating it.

| Field | Value |
| --- | --- |
| Set | Supporting record (entry and knowledge) |
| Standard | [Diátaxis](https://diataxis.fr/), how-to and tutorial forms |
| Answers | How do I complete this task, or learn this workflow, and how do I know I succeeded? |
| Absorbs | Setup walkthroughs, task procedures for developers or users, onboarding tutorials and troubleshooting for the guided task |
| Default home | `docs/guides/`; a docs site when that is established |
| Status | `draft`, `current` or `retired` |
| Written by | `implement`, or any other activity that changes a guided task |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A reader who was not in the conversation must be able to answer:

1. Is this the right guide for my task or learning goal?
2. What do I need before I start?
3. What are the ordered steps, and what should I see after each one?
4. What do I do if a step fails or my environment differs?
5. How do I know I succeeded?
6. Where do I go next, and where is the reference detail?

## Contract

```markdown
# <Task or learning outcome>

## Outcome
What the reader will be able to do, and the intended audience.

## Prerequisites
Access, tools, versions, configuration and starting state.

## Steps
Ordered actions with the expected observation after each consequential step.

## Verification
The observable result that establishes success.

## Recovery
Common failures, how to diagnose them and how to return to a safe state.

## Next
Related guides, reference, architecture or decisions.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Outcome.** State whether this is a how-to (complete a task) or a tutorial (learn by doing), and name the audience.
- **Prerequisites.** Name versions, access, configuration and starting state. Link setup or reference material instead of repeating it.
- **Steps.** Use numbered steps when later steps depend on earlier ones. Say what the reader should see, not only what to type.
- **Verification.** Give the observable result. "The command exits zero" is weaker than "the page loads and the saved item persists after reload."
- **Recovery.** Include the common failure branches and how to return to a safe state. Do not invent errors or fixes that were not observed or documented.
- **Next.** Link the related guide, reference, architecture view or decision.

### Status and evidence

- A guide is **draft**, **current** or **retired**. A retired guide links its replacement rather than leaving a stale path.
- If a step was not exercised, say so. Do not present a plausible command sequence as verified.

## Write it well

Keep each guide to one reader job. A how-to assumes the reader knows what they want and gets them there. A tutorial chooses the path for a learner and keeps it safe to repeat. Mixing either with a reference manual or a design explanation makes both harder to follow; link those instead.

Keep guides discoverable from the docs index and the README documentation map. Update a guide when a command, prerequisite, UI flow or supported version changes. An operator procedure for a known failure is a [runbook](runbook.md), not a guide.

Common failures:

- a list of commands with no expected observations;
- reference tables or design rationale inside the steps;
- prerequisites discovered only when a step fails;
- verification that only checks a command's exit status;
- invented failure branches and fixes;
- an obsolete guide left in place with no retirement or replacement link.

## Readiness checks

- Can a reader with the stated prerequisites complete the task without leaving the guide for basic steps?
- Is the form (how-to or tutorial) and the audience stated?
- Does each consequential step say what the reader should see?
- Does verification establish the outcome rather than a command's exit status?
- Are recovery branches drawn from observed or documented failures?
- Are unexercised steps marked, and do the links to reference and next steps resolve?

If the guide only lists commands or repeats the reference, it is not a guide.

## Handoff

The task performer needs the outcome, prerequisites, steps, verification, recovery and next action. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Run the API against a local database

## Outcome
How-to for backend contributors: run the API with a seeded local Postgres.

## Prerequisites
Docker 27, Node.js 22, a clean checkout at `main`.

## Steps
1. `docker compose up -d db`. Expected: `db` shows `healthy` in `docker compose ps`.
2. `pnpm db:migrate && pnpm db:seed`. Expected: "Seeded 3 users".
3. `pnpm dev`. Expected: "Listening on :3000".

## Verification
`curl localhost:3000/health` returns `{"db":"ok"}`.

## Recovery
If step 2 fails with "role does not exist", run `docker compose down -v` and repeat from step 1.

## Next
API reference; data model in the software design description.
```
