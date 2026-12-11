# Metadata reference

This page lists the allowed metadata values and the rules the validators apply. [Concepts](concepts.md) explains what the fields mean and why they exist. Metadata classifies skills for discovery, maintenance and generated inventories. It does not route work or grant permissions.

## Declared skill fields

Every local skill declares these fields under `metadata` in its `SKILL.md` frontmatter. Values are strings.

| Field | Allowed values | Rule |
| --- | --- | --- |
| `kind` | `system`, `activity`, `method`, `workflow`, `reference` | Required. `reference` is allowed but unused: material that is looked up belongs in a reference file inside a skill. The [concepts page](concepts.md#why-activities-and-what-kinds-of-skill-are-there) defines each kind. |
| `domain` | `development`, `design`, `delivery`, `operations`, `security`, `governance`, `product`, `saas`, `frontend`, `backend`, `database`, `ai`, `tooling`, `platform`, `documentation`, `visualization`, `browser-extension`, `native`, `go`, `typescript` | Required. The capability area. |
| `phase` | SDLC: `planning`, `requirements`, `design`, `implementation`, `testing`, `deployment`, `maintenance`; strategy: `understand`, `choose`, `commit`, `review`; both: `cross-phase` | Required. One primary phase, not a list. The strategy phases are valid only in the `strategy` plugin, and that plugin uses no SDLC phase. `implementation` includes the review that closes it before merge; `testing` covers verification; `deployment` covers release and rollout. `maintenance` covers corrective, adaptive, perfective and preventive change (ISO/IEC 14764), so `fix`, `improve` and `harden` sit there even when they start during delivery. Use `cross-phase` for systems, methods and workflows that span the lifecycle; an `sdlc` activity always takes one SDLC phase. The SDLC names follow [SDLC coverage](reference.md); the [strategy cycle](reference.md#phases-and-activities) explains the strategy names. |
| `scope` | `generic`, `stack-specific` | Required. A `stack-specific` skill also declares a non-empty `stack`. |
| `invocation` | `user`, `agent`, `both` | Required. Who the skill mainly serves. |
| `role` | `task`, `support` | Declared only by a `kind: system` skill. Derived for every other kind. |

## Derived labels

| Label | Derived from |
| --- | --- |
| `origin` | `local` for an authored skill; `upstream` for an acquired skill |
| `pack` | `extensions["com.joao-aires.agent-skills"].pack` in the owning `plugins/<plugin>/plugin.json` |
| `role` | `task` for `kind: activity`, otherwise `support`; a system skill declares it |

A local skill may repeat a derived label only if the value matches; the validator rejects a conflict. Acquired skills receive their full label set from `agent-depot.json` at build time, and their source files are not edited.

## Packs

| Pack | Contains | Plugins |
| --- | --- | --- |
| `sdlc` | The full lifecycle: development, delivery, operations, security and governance | `sdlc` |
| `product` | Business strategy before the SDLC | `strategy` |
| `craft` | Presentation and authoring craft | `documentation`, `visualization` |
| `technical` | Stack, discipline and platform expertise | Every other plugin |

A plugin declares one pack in its manifest, and its local skills inherit it.

## Native controls and labels

`user-invocable`, `disable-model-invocation` and the `invocation` label answer different questions.

| Control | Meaning | Blocks agent use? |
| --- | --- | --- |
| `user-invocable` (native, boolean) | A person can invoke the skill directly, for example as `/name` | No. It controls only the slash-command surface. |
| `disable-model-invocation` (native, boolean) | The agent must not select the skill on its own | Yes, unless a person or the task asks for it |
| `invocation` (label) | Who the skill mainly serves | No |
| `role` (label) | Packaging role | No |

`user-invocable: false` means "not a slash command", not "hidden from the agent". The validator rejects `invocation: user` together with `user-invocable: false`. A client file `agents/openai.yaml` must not allow implicit invocation when `disable-model-invocation` is true.

## Router skills

A router skill is a user-invoked alias that names model-invoked skills. `grill-me`, which points at `grilling`, is the current example. The validator checks that:

- the router sets `disable-model-invocation: true` and stays user-invocable;
- every target exists, is model-invoked and is not the router itself;
- no router points at another router.

Keep the body thin: it names the targets and carries no method of its own.

## Compositions

Names and skill links under a skill's `## Composition` section must resolve inside the same plugin. A capability in another plugin is described by its type, not by name; [concepts](concepts.md#connections) lists the connection types.

## Software type is not skill metadata

Do not add a `software_type` field to `SKILL.md` or to acquired labels. The type belongs to a component and is recorded in the change, the engagement thread or the component inventory. [Software types](../plugins/sdlc/skills/artifacts/references/software-types.md) own the four types.

The [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) lists every artifact type and its reference, generated from the artifact registry. Artifact types are not skill metadata either.

## Validation and generation

| Check | Command |
| --- | --- |
| Skill metadata, packs, routers, compositions and containment | `python scripts/validate_plugins.py` |
| Maintained links and names | `python scripts/check_collection.py` |
| Generated skill inventory | `python scripts/skill_map.py --inventory` |

`scripts/skill_schema.py` holds the allowed values. `validate_plugins.py` checks local skills; acquired labels are validated from `agent-depot.json` when the depot is read and at build time.

When you add or move a skill, declare its fields, link the owning contract or reference instead of copying it, and run the checks. Moving a skill to another plugin changes its pack to the destination's pack. Update local links, `agent-depot.json` and lock destinations for acquired skills, package counts, [migration](migration.md) notes and the generated inventory with it.
