# Install Conditor

Install the `sdlc` plugin, start a new session, and run `/sdlc:setup` once in your repository. Add other plugins only when the work needs them.

[Claude Code](#claude-code) · [Codex](#codex-and-chatgpt-desktop) · [VS Code](#vs-code-with-github-copilot) · [Other clients](#opencode-pi-and-other-clients) · [Session bootstrap](#session-bootstrap) · [Build the bundles](#build-the-bundles) · [Connections](#optional-project-connections)

The repository is a plugin marketplace. CI publishes the built plugins to the `claude-marketplace` branch, which also holds a Codex catalog. Only the Claude Code marketplace install has a recorded check: Claude Code 2.1.337 on 2026-12-07 installed `sdlc` and `strategy`. Discovery in a session, and every other route below, follow each client's documentation and are unverified here.

## Claude Code

```bash
claude plugin marketplace add joao-aires/agent-skills-public
claude plugin install sdlc@agent-skills-public
```

Add more plugins by name, such as `strategy@agent-skills-public`. In a new session, ask `/sdlc:system` for help or name an activity, such as `/sdlc:design`.

To update, run `claude plugin marketplace update agent-skills-public`, then `claude plugin update sdlc@agent-skills-public`, then `/reload-plugins` or start a new session. Third-party marketplaces do not auto-update unless you turn it on in `/plugin`. To remove, run `claude plugin uninstall sdlc@agent-skills-public` (add `--scope project` or `--scope local` if you installed at that scope). See [Claude Code's plugin guide](https://code.claude.com/docs/en/discover-plugins).

For a local build, pass each complete plugin directory: `claude --plugin-dir "$AGENT_PLUGINS_DIR/sdlc"`.

## Codex and ChatGPT desktop

```bash
codex plugin marketplace add joao-aires/agent-skills-public --ref claude-marketplace
```

Open the Plugins Directory (or `/plugins` in Codex CLI), install `sdlc` from Agent Skills Public, and start a new session. Refresh with `codex plugin marketplace upgrade agent-skills-public`; remove with `codex plugin marketplace remove agent-skills-public`. For a local build, copy the built plugin into the repository and add a `local` entry to `.agents/plugins/marketplace.json`, as the [OpenAI plugin guide](https://developers.openai.com/plugins/build/plugins) describes.

## VS Code with GitHub Copilot

Add the marketplace to your settings, then install `sdlc` from the Agent Customizations editor or by searching `@agentPlugins` in Extensions:

```json
{ "chat.plugins.marketplaces": ["joao-aires/agent-skills-public#claude-marketplace"] }
```

For a local build, use `"chat.pluginLocations": { "/absolute/path/built-plugins/sdlc": true }`. Plugin marketplaces are experimental in VS Code and may be controlled by your organization. See the [VS Code agent plugins guide](https://code.visualstudio.com/docs/agent-customization/agent-plugins).

## OpenCode, Pi and other clients

These clients read skill directories from a local build. Point them at the built plugin's `skills` folder with an absolute path, and keep the whole built package in place so relative resources resolve.

| Client | Where to add the path | Documentation |
| --- | --- | --- |
| OpenCode V2 | `skills` array in `opencode.json`, then invoke `@system` | [OpenCode skills](https://opencode.ai/v2/docs/skills/) |
| OpenCode V1 | A supported skill directory or link, such as `.opencode/skills/<name>` | [OpenCode V1 skills](https://docs.opencode.ai/docs/skills/) |
| Pi | `skills` array in `.pi/settings.json`, then `/skill:system`; `/reload` after a rebuild | [Pi skills](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) |
| Copilot CLI | `copilot --plugin-dir "$AGENT_PLUGINS_DIR/sdlc"` | [Copilot CLI plugins](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference) |
| Antigravity CLI | `agy plugin install "$AGENT_PLUGINS_DIR/sdlc"` (from a local trial; confirm against your version) | — |

Skill-directory routes load skills only. They do not configure MCP endpoints. To remove, delete the entries and start a new session. Read the [migration notes](../CHANGELOG.md#migration) before replacing an old installation.

The optional [sdlc-mod](../integrations/sdlc-mod/) integration is a local state aid for OpenCode, separate from the plugins.

## Session bootstrap

`sdlc` adds a short [session bootstrap](../plugins/sdlc/hooks/session-bootstrap.md) to each new session. What it says depends on whether the project is switched on:

- **Switched on.** `/letsgo` writes a `.conditor.md` file at the repository root, or in a parent folder to cover several repositories. In any folder under it, the agent starts software work with `intake` and follows the route it states, even for a small request.
- **Not switched on.** The agent works without the activities, so a throwaway script or page stays quick. Expertise skills still load. When the work starts to look meant to last, the agent suggests `/letsgo` once and never writes the file itself.

[Switch a project on](usage.md#switch-a-project-on) shows it step by step. A named activity, such as `/fix`, runs either way. Questions and explanations don't go through `intake`. A `.conditor.md` that says `process: off` switches its folder off, including a subfolder under a switched-on parent; `/letsgo off` writes it. Commit the file so everyone working in the repository gets the same process.

| Client | How it arrives | Setup |
| --- | --- | --- |
| Claude Code | Plugin `SessionStart` hook, on startup, `/clear` and compaction | None: it comes with the plugin |
| Cursor | Plugin `sessionStart` hook (`.cursor-plugin/plugin.json` in the build) | None beyond installing the built plugin |
| OpenCode | Plugin added to the first user message of each top-level session | Link it into a plugin folder: `ln -s "$AGENT_PLUGINS_DIR/sdlc/opencode/plugin.js" ~/.config/opencode/plugins/conditor-sdlc.js` |
| Pi | Extension added before the conversation on each request | Install the built `sdlc` folder as a Pi package; its `package.json` lists the extension and the skills |
| Others | Not delivered | Start with `/intake` or name an activity |

In a switched-on folder, a one-line turn reminder asks the agent, on each later prompt, to load the current step's skill, start with its *At a glance* First item and stop where the block says. Claude Code delivers it with a `UserPromptSubmit` hook, which also sends the full session text once when `/letsgo` ran mid-session; OpenCode and Pi check the file on each request. Cursor gets only the session text, so it picks up `/letsgo` in the next session.

To drive activities by hand, set `CONDITOR_BOOTSTRAP=off` in the environment that starts the client. Activities still name the next step and ask before moving on. `CONDITOR_BOOTSTRAP=on` acts as switched on without the file, for automated runs.

The bootstrap also gives the agent the path of `skills/system/scripts/search-skills.sh`, a plain shell script that each step's expertise search runs. It ranks every installed skill by name, description and metadata, across the plugins installed next to `sdlc` and the usual project and user skill folders of Claude Code, OpenCode, Cursor and Pi. To search other folders too, list them in `CONDITOR_SKILL_PATHS`, separated by colons. It needs only `sh`, `find` and `awk`.

Claude Code and OpenCode have been run with the bootstrap; the Cursor and Pi hooks follow those clients' documentation and have not been run. The [evaluation limits](../evals/README.md#recorded-evidence-and-limits) record the trials. OpenCode loads the plugin from its `plugins` folder, not from a path in `opencode.json`.

## Build the bundles

You need Git and Python 3.10 or newer. Building uses committed files only; it does not fetch upstream repositories or need Node.js.

```bash
git clone https://github.com/joao-aires/agent-skills-public.git
cd agent-skills-public
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-validation.txt
python scripts/build_plugins.py --destination ./built-plugins
export AGENT_PLUGINS_DIR="$(pwd)/built-plugins"
```

The destination must be new. To build and print the client command or configuration fragment in one step, run `python scripts/install_local.py --plugin sdlc --destination ./built-local --client claude`; `--client` accepts `claude`, `opencode`, `pi` or `vscode`. The helper writes only the build destination and never edits your client configuration.

Check a build with `python scripts/check_collection.py --built ./built-plugins --plugin sdlc`. This confirms the package contents, not that the client discovers the skills or that the agent follows them.

### Select additional bundles

`--plugin` replaces the default selection, so repeat `sdlc` when you want it. Use `--all` for every plugin; it cannot be combined with `--plugin`. Unknown names fail the build.

```bash
python scripts/build_plugins.py --plugin sdlc --plugin frontend-development \
  --plugin frontend-reactjs-development --destination ./built-react
```

Pick stack plugins only for technology the project has accepted. Rebuild into a new destination to update, and keep the old installation until the new one works.

## Optional project connections

`sdlc` declares hosted MCP endpoints in [mcp.json](../plugins/sdlc/mcp.json); `frontend-development` declares Figma, Mobbin and Refero in its own `mcp.json`.

| System | Endpoint | Authentication |
| --- | --- | --- |
| Atlassian (Jira, Confluence, Bitbucket) | `https://mcp.atlassian.com/v2/mcp` | OAuth 2.1 |
| GitHub, including Projects | `https://api.githubcopilot.com/mcp/` | OAuth or a personal access token |
| Linear | `https://mcp.linear.app/mcp` | OAuth 2.1 |
| Plane | `https://mcp.plane.so/http/mcp` | OAuth |

A declaration connects nothing and grants no write authority. Each server acts as the signed-in user. Connect only the system the work needs, use the narrowest scopes, and check the workspace before creating work items. Linear (`/mcp/readonly`) and GitHub (`/mcp/readonly`) offer read-only endpoints for inspection. Mobbin and Refero need paid plans; the agent asks before using them.
