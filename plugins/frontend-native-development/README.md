# Frontend native development plugin: Tauri and React Native clients

The `frontend-native-development` plugin carries one method for desktop and mobile clients built with TypeScript: Tauri for desktop and React Native/Expo for iOS and Android. It is stack-specific and applies after the client platform and backend contract are accepted.

Use this package when the work depends on native client mechanics: platform lifecycle, permissions, packaging, device and simulator verification, or the boundary between the client and an application backend.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [native-client-development](skills/native-client-development/SKILL.md) | method | Tauri and React Native/Expo client structure, platform lifecycle, packaging and native verification | A client verified on its supported targets; store submission needs its own approval |

## Optional expertise and fallback

Interface design, backend contracts and release practice come from those capabilities when installed. Without them, the agent uses the accepted design and the platform's documentation, and keeps the same acceptance.

## Boundaries

- General interface design and interaction method stay with the design activity.
- Web React and Next.js implementation belongs to the React package.
- Backend contracts, release authorization and store operations remain with their owners.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. The agent and the skill search select a skill by its description, so say what it covers and when to use it, in the words people type. Edit the owning `SKILL.md` and its references; the [maintainer reference](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md) covers checks and builds.
