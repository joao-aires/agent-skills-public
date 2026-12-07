# Install and update plugins

Build complete bundles, load them through your client's supported route, then inspect discovery in the application workspace. You need Git to clone this repository and Python 3.10+ with the validation dependencies installed. Building then uses committed resources without upstream access or Node.js. Client authentication is separate from building.

[Build](#build-the-bundles) · [One-command build](#build-and-print-a-client-fragment) · [Load in a client](#load-them-in-your-client) · [Compatibility](#compatibility-matrix) · [Additional bundles](#select-additional-bundles) · [Uninstall](#uninstall) · [Optional design connections](#optional-design-connections) · [Optional project connections](#optional-project-connections)

## Build the bundles

With Git and Python 3.10+ available, run in a POSIX shell:

```bash
git clone https://github.com/joao-aires/agent-skills-public.git
cd agent-skills-public
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-validation.txt
python scripts/build_plugins.py --destination ./built-plugins
export AGENT_PLUGINS_DIR="$(pwd)/built-plugins"
```

If you already have a checkout, start there instead of cloning again. The builder uses committed upstream skills and their resources for the selected plugin (sdlc by default), applying adaptations only in its output. It does not fetch upstream repositories. The destination must be new. [Additional bundles and rebuilds](#select-additional-bundles) use the same builder.

## Build and print a client fragment

After the environment above, one helper builds selected bundles and prints the command or configuration fragment for a client:

```bash
python scripts/install_local.py --plugin sdlc --destination ./built-local --client claude
python scripts/install_local.py --plugin sdlc --plugin strategy --destination ./built-more --client opencode
```

`--client` accepts `claude`, `opencode`, `pi` or `vscode`. Use a destination that does not exist yet; the helper refuses an existing one. The script writes the new build destination only. It does not edit your client configuration, create a marketplace entry or overwrite an existing destination. Copy the printed fragment into the client configuration yourself, then follow the matching section below.

For Codex and ChatGPT desktop, the local route needs a marketplace entry rather than a single path flag; use the copy and JSON steps under [Codex and ChatGPT desktop](#codex-and-chatgpt-desktop).

## Load them in your client

Open the application repository or an empty project workspace. The repository's default branch holds a Claude Code catalog at `.claude-plugin/marketplace.json` whose entries install the built bundles from the distribution branch. The `claude-marketplace` distribution branch contains built bundles, a Claude Code catalog at `.claude-plugin/marketplace.json` and a Codex catalog at `.agents/plugins/marketplace.json`. They reference the same complete packages. The [publish workflow](../.github/workflows/publish-claude-marketplace.yml) runs the full validation workflow at the same revision before publishing from `main`; a failed validation prevents publication. Publications retain Git history so an existing clone can fast-forward, and remove files no longer present in the build. Forks publish under their own owner when their Actions configuration permits it.

The client routes below cite primary documentation or, for Antigravity, a local trial note. Catalog generation and resource closure are tested locally; installation, discovery and updates in each native client still need verification for your installed version. Marketplace publication is separate from listing in a public plugin directory.

## Compatibility matrix

"Unverified" means the route has no recorded install-and-discovery run here. "Documented" means the client's primary documentation describes the route and the package shape is compatible. Only the Claude Code marketplace install has a recorded check; the [evidence page](evidence.md) explains what the checks do establish.

| Client | Route | Verification | Source |
| --- | --- | --- | --- |
| Claude Code | Repository marketplace, then `claude plugin install` | Install checked with Claude Code 2.1.337 on 2026-12-07 (`sdlc` 2.0.0 with 40 skills, `strategy` 0.4.0 with 12); discovery in a session unverified | [Claude Code plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces) |
| Claude Code | Local build with `--plugin-dir` | Unverified; route documented | [Claude Code CLI reference](https://code.claude.com/docs/en/plugins/cli-reference) |
| Codex | Published marketplace with `--ref claude-marketplace` | Unverified; route documented | [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) |
| ChatGPT desktop | Repo or personal marketplace entry | Unverified; host documented | [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins) |
| OpenCode V2 | Absolute `skills` entries in `opencode.json` | Unverified; route documented | [OpenCode V2 skills](https://opencode.ai/v2/docs/skills/) |
| OpenCode V1 | Supported skill directory or link | Unverified; route documented | [OpenCode V1 skills](https://docs.opencode.ai/docs/skills/) |
| Pi coding agent | Absolute `skills` entries in `.pi/settings.json` | Unverified; route documented | [Pi skills](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) |
| VS Code with GitHub Copilot | Marketplace setting or `chat.pluginLocations` | Unverified; host-documented and experimental | [VS Code agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins) |
| Copilot CLI | `--plugin-dir` with a complete built package | Unverified; route documented | [Copilot CLI plugins](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference) |
| Antigravity CLI | Prior local install command | Unverified; confirm against the installed version | Local trial note only |

### Claude Code

Add the marketplace and install a bundle:

```bash
claude plugin marketplace add joao-aires/agent-skills-public
claude plugin install sdlc@agent-skills-public
```

Both catalogs install the same built bundles. The default-branch catalog fetches each bundle from the `claude-marketplace` branch as a `git-subdir` source; `joao-aires/agent-skills-public#claude-marketplace` reads the distribution branch's own catalog directly and still works. Both are named `agent-skills-public`, so add only one. Right after a merge, the default-branch catalog can list a version that the distribution branch publishes a few minutes later.

Choose `/sdlc:system` in a new session for help choosing an activity, or request one directly, such as `/sdlc:implement`. Install additional bundles by qualified name, such as `strategy@agent-skills-public`.

Third-party marketplaces have automatic updates disabled by default. In `/plugin`, open Marketplaces, select this marketplace and enable auto-update if desired. To update manually:

```bash
claude plugin marketplace update agent-skills-public
claude plugin update sdlc@agent-skills-public
```

Refreshing the marketplace catalog alone does not update installed plugins. Run `/reload-plugins` in the active session, or start a new session, after an update. See [Claude Code's installation and update guide](https://code.claude.com/docs/en/discover-plugins#keep-plugins-updated).

For a local build, from the application workspace in the terminal where `AGENT_PLUGINS_DIR` is set:

```bash
claude --plugin-dir "$AGENT_PLUGINS_DIR/sdlc"
```

Repeat `--plugin-dir` for additional bundles. Pass each complete plugin directory, not its parent build directory. The [manifest reference](https://code.claude.com/docs/en/plugins-reference) documents standard `skills/` discovery without a Claude-specific manifest. This loads skills; it does not translate portable `mcp.json` into Claude's `.mcp.json` configuration.

### Codex and ChatGPT desktop

Codex has a separate marketplace catalog format, generated alongside the Claude catalog. Register the distribution source:

```bash
codex plugin marketplace add joao-aires/agent-skills-public --ref claude-marketplace
codex plugin marketplace list
```

In a supported client, open the Plugins Directory, choose Agent Skills Public and install sdlc. Codex CLI also provides `/plugins`. Start a new chat/session and select `system` or an activity such as `implement`. Supported ChatGPT desktop Work/Codex surfaces can use repo or personal marketplaces; registering a source does not publish it to the universal directory or your organization's managed catalog. Workspace-wide GitHub imports follow the administrator's separate setup.

Refresh the registered Git marketplace with:

```bash
codex plugin marketplace upgrade agent-skills-public
```

Then check the installed plugin in the client and start a new session. Source registration, marketplace refresh and activation in an existing session are different steps; do not assume a changed source is already loaded. Follow the [official OpenAI packaging and marketplace guide](https://developers.openai.com/plugins/build/plugins) and [supported plugin surfaces](https://learn.chatgpt.com/docs/plugins) for your client. The Codex IDE extension is not a plugin installation surface in that guide; use supported skill discovery or the host's documented plugin support instead.

For a local build, copy the complete bundle to a new directory in the application repository:

```bash
mkdir -p .local-agent-plugins
cp -R "$AGENT_PLUGINS_DIR/sdlc" .local-agent-plugins/sdlc
```

Add or merge the following into `.agents/plugins/marketplace.json`, preserving existing entries:

```json
{
  "name": "project-guidance",
  "interface": { "displayName": "Project guidance" },
  "plugins": [
    {
      "name": "sdlc",
      "source": { "source": "local", "path": "./.local-agent-plugins/sdlc" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Productivity"
    }
  ]
}
```

Paths are relative to the marketplace root, not `.agents/plugins/`. Restart the desktop app, install sdlc from Project guidance and start a new chat. For local updates, replace only a preserved, deliberately managed bundle copy and restart as described in the official guide. Add entries for other chosen bundles. Raw source directories contain unadapted upstream snapshots; expose built packages instead.

### OpenCode

OpenCode skill sources are different from its executable JavaScript plugins. Keep the built bundles intact and load their skill directories.

For **OpenCode V2**, merge absolute directories into the `skills` array in `opencode.json` or `opencode.jsonc`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["/absolute/path/built-plugins/sdlc/skills"]
}
```

Start `opencode` in the application workspace, confirm discovery and request `@system`. Replace the example path and add one source for each chosen bundle. Rebuild into a new destination when updating, repoint the configured sources and start a new session. The [V2 skill guide](https://opencode.ai/v2/docs/skills/) documents these sources and invocation controls.

For **V1**, use the locations and permissions in its [skill guide](https://docs.opencode.ai/docs/skills/), rather than V2 configuration. A skill-directory link in a supported source such as `.opencode/skills/<name>` can retain the complete built package at its original location, so relative resources remain available. Preserve existing entries and confirm how your installed version resolves links and invocation controls. Skill-source loading does not configure MCP endpoints.

### Pi coding agent

Pi can read skill directories without converting these bundles into executable extensions or Pi packages. Merge absolute paths into the `skills` array in the application repository's `.pi/settings.json`:

```json
{
  "skills": ["/absolute/path/built-plugins/sdlc/skills"]
}
```

Start Pi in the application workspace, inspect startup diagnostics and explicitly invoke `/skill:system`. Add directories for other chosen bundles. After rebuilding, update these paths and run `/reload`, then confirm discovery. Absolute paths avoid confusing project settings paths, which resolve from `.pi`. Keep the surrounding package and its resources intact. This route does not install MCP services or JavaScript extensions. See Pi's [skills](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md) and [resource settings](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/settings.md#resources).

### VS Code with GitHub Copilot

VS Code is the editor; the selected agent harness determines which customizations it loads. For Copilot's plugin support, merge this into your settings while preserving other marketplaces:

```json
{
  "chat.plugins.marketplaces": ["joao-aires/agent-skills-public#claude-marketplace"]
}
```

Open the Agent Customizations editor or search `@agentPlugins` in Extensions, then find and install sdlc. Marketplace settings are experimental and may be controlled by your organization. VS Code uses the Claude-compatible catalog on this branch; it does not require the Codex catalog.

For local builds, register complete plugin directories instead:

```json
{
  "chat.pluginLocations": {
    "/absolute/path/built-plugins/sdlc": true
  }
}
```

Check discovery in the selected harness. For updates, use Extensions: Check for Extension Updates, or the update operation in the interface where you installed the plugin. Do not assume separate plugin management interfaces share an inventory. The [VS Code plugin guide](https://code.visualstudio.com/docs/agent-customization/agent-plugins) covers marketplace refs, local directories and update behavior. For skill-only discovery, consult the [Agent Skills guide](https://code.visualstudio.com/docs/agent-customization/agent-skills); preserve package-relative resources rather than copying only `SKILL.md`. Other harnesses in VS Code follow their own client guidance.

### Other clients

For Copilot CLI, load a built package with `copilot --plugin-dir "$AGENT_PLUGINS_DIR/sdlc"` and inspect available skills with the [CLI's plugin commands](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference).

For Antigravity CLI, the prior trial route was `agy plugin install "$AGENT_PLUGINS_DIR/sdlc"`, followed by `agy plugin list --json`. Confirm these commands against the installed version before relying on them. Client authentication and discovery do not establish workflow adherence.

For any skill-only client, retain the complete built package and use supported directory sources or links. Copying a skill away from package-root framing can break relative references. Check explicit invocation controls rather than treating metadata as enforcement. Read [migration](migration.md) before replacing old installations.

## Select additional bundles

Explicit `--plugin` arguments replace the default selection; repeat sdlc when you want it included. For a Python/React application with generic interface and service methods:

```bash
python scripts/build_plugins.py \
  --plugin sdlc \
  --plugin frontend-development \
  --plugin backend-development \
  --plugin backend-python-development \
  --plugin frontend-reactjs-development \
  --destination ./built-python-react
```

Select an exact plugin name from the [plugin table](../README.md#what-you-get). Unknown names fail the build; there is no separate `delivery` plugin because delivery, operations, security and governance are included in sdlc. Add strategy for product and business work, and documentation or visualization for those capabilities. AI-development supplies generic AI methods without a provider framework; select ai-python-development, ai-adk-development or ai-langchain-development only for an accepted implementation. Tool and infrastructure expertise are explicit additions too.

To inspect every package rather than choose an application stack:

```bash
python scripts/build_plugins.py --all --destination ./built-all-plugins
```

`--all` and `--plugin` are mutually exclusive. Every destination must be new; replace client installations only after preserving local changes. Load each chosen built plugin through the client examples above, repeating its supported flag, marketplace entry, skill-source path or install operation as appropriate. Source directories contain authored skills and raw acquired snapshots; builds apply the collection’s adaptations and add provenance notices. Application dependencies and live tools remain separate.

For structural verification of the default build:

```bash
python scripts/check_collection.py --built ./built-plugins --plugin sdlc
```

For a selected multi-plugin build, repeat the checker's `--plugin` arguments to match it. With no checker selection, `--built` expects the full collection. These checks establish resources/inventory, not client discovery or agent adherence.

## Verify installation and update

The build should create one directory per selected plugin, containing its manifest, local and acquired skills, resources and source notices. Confirm that the client lists the bundles or skills you selected. If discovery is incomplete, check that you loaded built directories, used absolute paths where required and preserved the complete directory contents.

Discovery verifies availability. Actual execution and adherence need separate [behavior trials](../evals/README.md). Keep the old installation until its replacement builds and is discoverable; follow [migration](migration.md) for old copies or links. Never overwrite local changes without preserving them.

## Uninstall

Remove only the installation. Project artifacts, engineering records and local edits remain yours unless you deliberately delete them.

**Claude Code**

```bash
claude plugin uninstall sdlc@agent-skills-public
```

Add `--scope project` or `--scope local` when the plugin was installed at that scope. To remove the marketplace and every plugin installed from it, run `claude plugin marketplace remove agent-skills-public`; the client names the affected plugins before confirming. Restart the session or run `/reload-plugins` after the change. See [Claude Code's management commands](https://code.claude.com/docs/en/discover-plugins#manage-installed-plugins).

**Codex and ChatGPT desktop**

Remove or disable the plugin in the client's Plugins Directory. To remove the registered source, run:

```bash
codex plugin marketplace remove agent-skills-public
```

Start a new session or restart the desktop app. A local marketplace plugin is removed by deleting its marketplace entry and its preserved bundle copy; do not delete a shared project directory that other entries use. See [OpenAI's marketplace commands](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli).

**OpenCode, Pi and other skill-only clients**

Remove the bundle's entries from the `skills` array or skill directory, then reload or start a new session. If you linked a complete package into a skill directory, remove the link, not the built package unless you are also deleting the build. Do not remove only `SKILL.md` from a package that still contains relative resources.

**VS Code with GitHub Copilot**

Uninstall the plugin in Extensions or the Agent Customizations editor. Remove its marketplace reference or `chat.pluginLocations` entry if you added one, and confirm the selection in your active harness. The [VS Code plugin guide](https://code.visualstudio.com/docs/agent-customization/agent-plugins) covers the host behavior.

**Local builds**

Stop passing the bundle to `--plugin-dir` or remove it from the configured path list. Delete the build destination only after confirming that nothing else points at it. Rebuild into a new destination for the next update; do not overwrite a directory the client is using.

## Optional design connections

The frontend-development bundle declares optional remote endpoints in [mcp.json](../plugins/frontend-development/mcp.json):

| Service | Endpoint | Access |
| --- | --- | --- |
| Figma | `https://mcp.figma.com/mcp` | OAuth; design-tool access |
| Mobbin | `https://api.mobbin.com/mcp` | OAuth; paid Mobbin plan |
| Refero | `https://api.refero.design/mcp` | OAuth or bearer token; paid Refero plan |

Figma is the design-tool connection. Mobbin and Refero are design-reference libraries used by [UX research](../plugins/frontend-development/skills/ux-research/SKILL.md). None is required: [UI/UX Pro Max](../plugins/frontend-development/skills/ui-ux-pro-max/SKILL.md), the repository's design system, user-supplied references and local/public research remain available. The declarations do not establish authenticated access.

Connect only when the requested work needs the service. For Mobbin or Refero, ask before use and respect the answer; no answer means skip. Verify plan access, rate limits and data-sharing constraints, and do not send confidential designs to a third-party service without permission. Follow [Figma's client setup](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) when connecting Figma; avoid duplicate configuration if the official client plugin already supplies the connection.

## Optional project connections

The `sdlc` plugin declares optional hosted endpoints for common project-management systems in [mcp.json](../plugins/sdlc/mcp.json):

| System | Endpoint | Authentication |
| --- | --- | --- |
| Atlassian (Jira, Confluence, Bitbucket) | `https://mcp.atlassian.com/v2/mcp` | OAuth 2.1 |
| GitHub, including Projects | `https://api.githubcopilot.com/mcp/` | OAuth or a personal access token |
| Linear | `https://mcp.linear.app/mcp` | OAuth 2.1 |
| Plane | `https://mcp.plane.so/http/mcp` | OAuth |

Each server acts as the signed-in user and inherits that account's permissions. The declaration does not establish authenticated access or write authority, and declaring all four does not connect them. Connect only when the requested work needs that system, use the narrowest account and scopes the task allows, and verify the intended workspace, project or repository before creating or changing work items. Preserve existing project policy and authorization; an MCP connection does not expand the requested action scope.

Linear also exposes read-only access at `https://mcp.linear.app/mcp/readonly`. GitHub exposes read-only variants such as `https://api.githubcopilot.com/mcp/readonly`; the declared `X-MCP-Toolsets: default,projects` header adds Projects tools to its default set. Use a read-only endpoint when the task only needs to inspect work.

After installation, [choose your first activity](usage.md#invoke-an-activity).
