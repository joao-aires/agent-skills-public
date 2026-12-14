# Documentation plugin: explanation, technical writing and prose craft

The `documentation` plugin supplies writing craft: live explanation, document-level technical writing, instruction craft for coding agents and optional prose editing. Use it when the question is how to explain or write something for its reader, including an agent that must follow it. It does not decide what a document must contain, where it lives, what status it carries, or whether an architecture view is complete.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [explain](skills/explain/SKILL.md) | method | Making one concept click for one reader | Open questions (research) or a durable document (technical writing) |
| [technical-writing](skills/technical-writing/SKILL.md) | method | Reader fit, structure, precision and navigation; document shapes and a review rubric | Required content, status or placement |
| [humanizer](skills/humanizer/SKILL.md) | method (acquired) | Prose polish that keeps technical meaning, caveats, commands and links | Content decisions |
| [skill-authoring](skills/skill-authoring/SKILL.md) | method | Creating, revising or reviewing a skill | Writing the domain content itself |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | method (acquired) | Instruction structure for skills, `AGENTS.md`/`CLAUDE.md` and references | Skill design decisions |
| [handoff](skills/handoff/SKILL.md) | workflow (acquired, user-invoked) | A temporary handoff note for another agent | Durable documentation |

## Optional expertise and fallback

Three layers meet in a document. The artifact contract says what it must contain, its status and where it lives. The domain method supplies the subject and the evidence. This plugin supplies the craft. When an artifact system is installed, it owns the contract, guide and home; current-state architecture explanation belongs to its software design description. Without one, the agent uses the project's own documentation conventions and existing documents as the contract, and says when none exists. Craft alone cannot say that a change needs an ADR or that an architecture is verified.

## Boundaries

`explain` works from established material and does not invent a mechanism to fill a factual gap. `technical-writing` describes common document shapes for recognition, not mandatory templates. A writing request does not authorize changing the product or restructuring folders.

## Upstream sources

`humanizer` comes from `blader/humanizer` at `225a6f3`; `writing-for-agents` and `handoff` come from `mattpocock/skills` at `4588b32`. All are MIT, and each keeps its `UPSTREAM-LICENSE.txt`.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit the local `skills/*/SKILL.md` files and their references. Update acquired folders only through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots). Renamed and moved skills are listed in the [changelog migration notes](https://github.com/joao-aires/agent-skills-public/blob/main/CHANGELOG.md#migration).
