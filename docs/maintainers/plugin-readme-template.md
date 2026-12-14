# Plugin README template

A plugin README helps two readers: someone deciding whether to install the plugin, and a maintainer deciding where a rule belongs. Keep it near 300 words. It is not a skill catalog: per-skill detail lives in each `SKILL.md`. `sdlc` may run to about 600 words because it carries the collection's model; it links the [concepts](../concepts.md) and [reference](../reference.md) pages instead of restating them.

## Shape

```markdown
# <Plugin> plugin: <one-line job>

<One paragraph: what the plugin is for, when to use it, and what it does not own.>

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [<skill>](skills/<skill>/SKILL.md) | activity, method or workflow (acquired) | <responsibility> | <boundary> |

## Optional expertise and fallback

<What the plugin expects from other capabilities, named by capability, and what the agent does when they are absent.>

## Authority and optional tools

<MCP endpoints and external systems: declared versus connected. Actions that need scope from the request.>

## Upstream sources

<One line or a short table per acquired source: repository, pin, license.>

## Maintenance

<Version in plugin.json; which files to edit; how acquired folders are updated.>
```

## Rules

- **Facts come from the branch.** Take names, kinds and descriptions from each skill's frontmatter and the pins from `agent-depot.json`.
- **Name capabilities, not skills.** Never name another plugin's skill as a dependency. Say what the agent does when that capability is missing.
- **Stay inside the plugin.** Relative links must resolve inside the plugin, because built packages cannot reach repository files. Link repository pages with absolute `https://github.com/joao-aires/agent-skills-public/blob/main/<path>` URLs.
- **Keep required sections.** Plugins whose skills carry the `composition-framing` adaptation get a pointer to this README, so it must cover scope, optional expertise and fallback.
- **Omit what does not apply.** Drop the tools section when there are none, and the upstream section when every skill is local.
- **Keep records the source catalogue assigns here.** When [sources](sources.md) says a source link is recorded in the plugin README, keep it.

Run the [prose review](../../plugins/documentation/skills/technical-writing/references/prose-review.md) before committing, and update the README when ownership, boundaries or acquisitions change.
