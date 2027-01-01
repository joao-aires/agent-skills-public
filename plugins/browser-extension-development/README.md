# Browser extension development plugin: Chrome Manifest V3 end to end

The `browser-extension-development` plugin carries methods for Chrome Manifest V3: architecture, permissions and trust boundaries, extension surfaces, real-extension testing and store delivery. It is stack-specific and assumes the extension decision is already made.

Use this package when the work depends on how Chrome extensions actually behave: service-worker lifecycle and restarts, messaging and persistence, permission grants and content-script boundaries, popup and panel surfaces, testing against a real loaded extension, and a production package that a store will accept.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [browser-extension-development](skills/browser-extension-development/SKILL.md) | method | MV3 entry points, background lifecycle, messaging, persistence, migration and debugging | The accepted extension behavior, implemented |
| [browser-extension-security](skills/browser-extension-security/SKILL.md) | method | Permissions, trust boundaries, content-script messaging, privacy and least privilege | A permission and trust-boundary decision or finding |
| [browser-extension-ui](skills/browser-extension-ui/SKILL.md) | method | Task-to-surface matching across popup, side panel, options, content UI and commands | The surfaces implemented or assessed |
| [browser-extension-testing](skills/browser-extension-testing/SKILL.md) | method | Unit, component and real-extension tests, worker restart, lifecycle and site permissions | Results per evidence level, with what was not run |
| [browser-extension-delivery](skills/browser-extension-delivery/SKILL.md) | method | Production ZIP contents, listing and privacy evidence, store readiness | The stage the request authorized, from readiness to publication |

## Optional expertise and fallback

General interface design, application security and release practice come from those capabilities when installed. Without them, the agent uses project evidence and current Chrome documentation, and keeps the same acceptance.

## Boundaries

- Web application design and general interface work stay with their generic activities.
- Store account operations, publisher identity and payment details are not automated here.
- A failed store review is evidence to act on; this package does not bypass review or permissions.

## Upstream sources

The skills are written here. A public extension skill collection was reviewed for ideas; [sources](references/sources.md) records its revision and license findings.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Edit the owning `SKILL.md` and its references; the [maintainer reference](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md) covers checks and builds.
