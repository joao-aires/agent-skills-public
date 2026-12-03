# Skill size and reference discipline

Every local `plugins/*/skills/*/SKILL.md` body stays at or below 200 lines. A larger body is allowed only when it is named as a reviewed exception in [the size baseline](../../tests/skill_size_baseline.json) **and** has a `references/` directory. The baseline records today's exceptions; it is not a quota to fill.

## Why the body has a budget

The `SKILL.md` body is the part loaded when a skill is selected. It shares the context window with the request, project evidence, other selected capabilities and the work itself. A large body spends that budget before the agent has decided which branch of the method matters.

Detail that is stable, conditional or example-heavy belongs in adjacent `references/` files and is loaded only when its branch applies. That is progressive disclosure at the package boundary: the invoked body owns the outcome, method, judgment and stopping point; references carry decision tables, worked examples and variant-specific procedure. The audit is a size signal, not a quality score: a short skill can still be vague, and a justified table is better than a compressed rule.

| Content | Home |
| --- | --- |
| Outcome, method, judgment, completion evidence | `SKILL.md` body |
| Stable tables, worked examples, variant procedure | `references/` beside the skill |
| Deterministic check or transformation | `scripts/` beside the skill |
| Output template, fixture or icon | `assets/` beside the skill |

## The check

```bash
python scripts/audit_skill_sizes.py
python scripts/audit_skill_sizes.py --check
```

The report prints every local skill's lines and bytes, the local median, p90 and maximum, the over-200 local skills and whether each has `references/`, and the reviewed exceptions. Acquired snapshots declared in `agent-depot.json` are reported separately: they are immutable here, so they never fail the local gate.

`--check` exits non-zero only for a local regression:

- a local skill over 200 lines that is not in the baseline;
- any local skill over 200 lines without a `references/` directory, including a baselined skill.

A large acquired snapshot, a stale baseline entry or an unusual byte count does not fail the check by itself. See the report before treating a number as a problem.

## Baseline policy

The baseline lives at [tests/skill_size_baseline.json](../../tests/skill_size_baseline.json). Keep it small and treat each entry as a reviewed exception with a reason.

- Only an existing local exception may be listed. A new skill over the limit is split or moved to references; it is not added to the baseline.
- Every entry states why the invoked body must keep the material: an activity entry point, a method that cannot be deferred, or required decision tables.
- An entry does not waive the `references/` requirement.
- Remove an entry when the skill comes back under the limit. Do not add headroom or list a skill "just in case".
- When a deliberate edit changes a listed skill, recheck the report and keep the reason accurate. The baseline is not permission for the exception to absorb unrelated growth.

The current exception is `business-strategy`: its body coordinates twelve strategy activities and must keep the six-question method, the mode and option-set gates, and the request-routing, mode and review tables visible on invocation. The specialist methods already live in its `references/`.

## Adding or expanding a skill within budget

1. Start with the decision the skill helps make and the evidence that marks completion. Most skills need far less than 200 lines.
2. Keep the method and its judgment in the body. Move a stable checklist, long table, worked example or variant procedure into `references/<topic>.md`, linked from the point where that branch applies.
3. Keep a reference discoverable: say when to load it and what decision it supports. A reference that is never selected is dead weight.
4. Use a script for a deterministic transformation or check, and an asset for something consumed in the result rather than read as guidance.
5. Run `python scripts/audit_skill_sizes.py --check` before handoff. A new over-limit local skill fails until the body is reduced or the detail moves beside it.

[Skill authoring](../../plugins/documentation/skills/skill-authoring/SKILL.md) owns the drafting and review loop; [writing for agents](../../plugins/documentation/skills/writing-for-agents/SKILL.md) owns instruction craft. This page only sets the packaging budget.
