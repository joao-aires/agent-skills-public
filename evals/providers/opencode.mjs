/* OpenCode client: one `opencode run` per turn, in the copied workspace, with
 * an isolated config home that lists the bundles' skill folders and links the
 * session bootstrap plugin a bundle ships, as an installation does. */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { binaryVersion, runSession, safe } from './session.mjs';
import { parseOpenCode } from './transcript.mjs';

export { conversationTurns } from './driver.mjs';

const BIN = process.env.OPENCODE_BIN || 'opencode';
// Read once, when the first case runs; importing the module never spawns the client.
let versionCache = null;
const clientVersion = () => (versionCache ??= binaryVersion(BIN));

// Kept for callers of the earlier provider API.
export function parseEvents(stdout) {
  const { text, toolCalls, cost, tokens } = parseOpenCode(stdout);
  return { text, toolCalls, cost, tokens };
}

export function openCodeClient(config = {}) {
  const model = process.env.OPENCODE_MODEL || config.model || 'opencode-go/deepseek-v4.1-flash';
  let configHome = null;
  return {
    name: 'opencode',
    model,
    version: clientVersion(),
    check(sources) {
      // A missing bundle would let a case pass without the skills it asserts on.
      const missing = sources.map((dir) => path.join(dir, 'skills')).filter((dir) => !fs.existsSync(dir));
      return missing.length
        ? `bundle skills not found: ${missing.join(', ')}. Build them with scripts/build_plugins.py (see evals/scripts/bundles.mjs).`
        : null;
    },
    // XDG_CONFIG_HOME is isolated: opencode/opencode.json and the linked bootstrap plugin.
    // XDG_DATA_HOME is NOT isolated: provider credentials live there, and a fresh
    // data home fails with provider.no-route. Set OPENCODE_DATA_HOME to a
    // dedicated, seeded data home for CI.
    prepare({ runRoot, sources, home }) {
      configHome = path.join(runRoot, 'config');
      fs.mkdirSync(path.join(configHome, 'opencode'), { recursive: true });
      fs.writeFileSync(
        path.join(configHome, 'opencode', 'opencode.json'),
        JSON.stringify(
          {
            $schema: 'https://opencode.ai/config.json',
            skills: sources.map((dir) => path.join(dir, 'skills')),
            permission: { webfetch: 'deny', websearch: 'deny' },
          },
          null,
          2,
        ),
      );
      const plugins = path.join(configHome, 'opencode', 'plugins');
      for (const dir of sources) {
        const plugin = path.join(dir, 'opencode', 'plugin.js');
        if (!fs.existsSync(plugin)) continue;
        fs.mkdirSync(plugins, { recursive: true });
        fs.symlinkSync(plugin, path.join(plugins, `${path.basename(dir)}.js`));
      }
      return {
        XDG_CONFIG_HOME: configHome,
        XDG_CACHE_HOME: path.join(runRoot, 'cache'),
        // With an isolated HOME the default data home would be empty, so credentials
        // come from the real one explicitly.
        ...(process.env.OPENCODE_DATA_HOME
          ? { XDG_DATA_HOME: process.env.OPENCODE_DATA_HOME }
          : home
            ? { XDG_DATA_HOME: process.env.XDG_DATA_HOME || path.join(os.homedir(), '.local', 'share') }
            : {}),
      };
    },
    // Every turn continues one session. A unique suffix prevents resuming a
    // previous run's session, which would remember an old workspace path.
    turn({ text, state, workspace, env, timeoutSec }) {
      state.session ||= `ses_eval_${safe(state.caseId).replaceAll('.', '_')}_${state.runRoot.split('-').pop().toLowerCase()}`;
      const args = ['run', '--standalone', '--archived', '--auto', '--format', 'json', '--session', state.session, '-m', model, '--', text];
      return spawnSync(BIN, args, { cwd: workspace, env, encoding: 'utf8', maxBuffer: 128 * 1024 * 1024, timeout: timeoutSec * 1000 });
    },
    parse(stdout) {
      return parseOpenCode(stdout, { model });
    },
    describe() {
      return { opencode: BIN, dataHome: process.env.OPENCODE_DATA_HOME || '(inherited)', configHome };
    },
  };
}

export default class OpenCodeProvider {
  constructor(options = {}) {
    this.config = options.config || {};
  }

  id() {
    return 'opencode-run';
  }

  async callApi(prompt, context) {
    return runSession(openCodeClient({ ...this.config, ...(context?.providerConfig || {}) }), prompt, context);
  }
}
