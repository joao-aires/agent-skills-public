# Minimal change

Use this ladder when deciding how much solution to add. It is a decision aid, not a rule that every change must be small: the smallest correct change is the one that meets the accepted outcome without adding unnecessary surface.

The ladder is adapted from Ponytail ([repository](https://github.com/dietrichgebert/ponytail), commit [`ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`](https://github.com/dietrichgebert/ponytail/commit/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10)). This repository adopts the ladder only. It does not adopt Ponytail's persona, mode levels, commands or benchmark claims, and it does not treat a lower rung as a reason to skip understanding, safety or evidence.

## Before the ladder

Understand the problem first. Read the changed code, trace the real flow from entry point to result, and check the accepted requirements and project conventions. The ladder starts after that reading, not instead of it.

Lazy about the solution, never about the reading.

## The ladder

Stop at the first rung that holds. State why the lower rungs do not apply when you add something new.

1. **Do nothing.** Does this need to exist? Is the requested behavior already satisfied, or is the requirement speculative? If the outcome has no consumer or acceptance, return the finding instead of building.
2. **Reuse.** Does the repository already have this behavior, component, helper or pattern? Does the standard library, a native platform feature or an installed dependency provide it? Reuse the accepted thing instead of growing a parallel one.
3. **Delete.** Can removing code, configuration or a layer achieve the outcome? Remove the stale path, duplicate implementation or unnecessary abstraction before adding a replacement.
4. **Simplify.** Can it be one line, one configuration value, a smaller interface or a narrower branch? Keep the change inside the existing structure and conventions.
5. **Add the minimum.** Only then write the smallest correct implementation that meets the accepted outcome. Leave one focused test where the change has logic, a branch, a parser, money or a security boundary.

Ponytail's ladder separates reuse into existing code, standard library, native platform feature and installed dependency. The grouped form above keeps that order; choose the earliest category that holds.

## What "minimal" does not mean

A lower rung is never a reason to remove the parts that make the change correct. These are part of the minimum, not optional polish:

- Trust-boundary validation, authorization, authentication and secret handling.
- Data-loss prevention, failure handling and recovery for the accepted risk.
- Accessibility, keyboard operation and semantic structure for affected interfaces.
- Error paths and observable behavior that the requirements promise.
- The evidence needed to support the claim: a focused test, a command result, an observation or an explicit limit.
- Compatibility and migration work required by the accepted change.

A change that removes one of these to look smaller is a defect with a smaller diff. Use [design-security](../../design-security/SKILL.md) for trust boundaries, [test](../../test/SKILL.md) for evidence, and the [quality bar](../../artifact-system/references/quality-bar.md) for artifact claims.

## Record the decision

Record the rung in the change record or pull request when the choice is consequential: reused an existing component, deleted a path instead of adding a flag, or added a new dependency because the lower rungs did not hold. A sentence is enough. Do not create a template for every edit.

If you add code, the review should be able to see why reuse, deletion and simplification were insufficient. If you cannot explain that, the addition is probably premature.

## Worked shape

| Situation | Lower rung | Result |
| --- | --- | --- |
| A date picker is requested and the design system already has an input | Reuse | Use the existing input with the platform's native date control; do not build a calendar. |
| A list endpoint returns too many rows | Reuse or simplify | Use the existing pagination helper and contract; do not add a second pagination scheme. |
| A feature flag guards code with no active consumer | Do nothing or delete | Remove the unused path instead of adding configuration around it. |
| A share link needs an opaque token | Add the minimum | Reuse the project's token and URL helpers, add the narrow endpoint and one test; do not introduce an authorization service. |

These are illustrative shapes, not recorded runs. The owning activity decides the actual scope and evidence.
