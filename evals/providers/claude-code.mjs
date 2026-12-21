/* Claude Code client: one `claude -p` per turn in the copied workspace, with
 * each bundle passed as `--plugin-dir`. The first turn fixes the session id and
 * later turns resume it, so a conversation is one session.
 *
 *   claude -p --output-format stream-json --verbose --model <model>
 *     --setting-sources project,local --strict-mcp-config
 *     --permission-mode bypassPermissions --disallowedTools WebFetch WebSearch
 *     --plugin-dir <bundle>... (--session-id <uuid> | --resume <uuid>)
 *
 * `--setting-sources project,local` leaves out the user's settings, so plugins
 * and hooks the user enabled do not load; `--strict-mcp-config` with no MCP
 * config loads no MCP servers. Credentials still come from the user's login, and
 * the agent runs with an empty HOME, so personal skills in ~/.claude/skills
 * are not visible (see the README limits). */
import { spawnSync } from 'node:child_process';
import { randomUUID } from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { binaryVersion, runSession } from './session.mjs';
import { parseClaudeCode } from './transcript.mjs';

const BIN = process.env.CLAUDE_BIN || 'claude';
// Read once, when the first case runs; importing the module never spawns the client.
let versionCache = null;
const clientVersion = () => (versionCache ??= binaryVersion(BIN));

export function claudeArgs({ model, sources, sessionId, resume, budget }) {
  const args = [
    '-p',
    '--output-format',
    'stream-json',
    '--verbose',
    '--model',
    model,
    '--setting-sources',
    'project,local',
    '--strict-mcp-config',
    '--permission-mode',
    'bypassPermissions',
    '--disallowedTools',
    'WebFetch',
    'WebSearch',
  ];
  for (const dir of sources) args.push('--plugin-dir', dir);
  if (resume) args.push('--resume', sessionId);
  else args.push('--session-id', sessionId);
  if (budget) args.push('--max-budget-usd', String(budget));
  return args;
}

export function claudeCodeClient(config = {}) {
  const model = process.env.CLAUDE_MODEL || config.model || 'sonnet';
  let plugins = [];
  return {
    name: 'claude-code',
    model,
    version: clientVersion(),
    // Claude Code loads a plugin from its manifest, which only a build has.
    check(sources) {
      const missing = sources.filter((dir) => !fs.existsSync(path.join(dir, '.claude-plugin', 'plugin.json')));
      return missing.length
        ? `built plugin not found: ${missing.join(', ')}. Build the bundles into evals/.bundle or set EVAL_SKILLS_DIR (see evals/README.md).`
        : null;
    },
    // The agent's HOME is empty, so ~/.claude/skills and settings stay out. A file
    // credential (Linux) is copied in; CLAUDE_CODE_OAUTH_TOKEN and ANTHROPIC_API_KEY
    // pass through. Where the login lives in a keychain, set EVAL_REAL_HOME=1.
    prepare({ sources, home }) {
      plugins = sources;
      if (home) {
        const credentials = path.join(os.homedir(), '.claude', '.credentials.json');
        if (fs.existsSync(credentials)) {
          fs.mkdirSync(path.join(home, '.claude'), { recursive: true });
          fs.copyFileSync(credentials, path.join(home, '.claude', '.credentials.json'));
        }
      }
      return {};
    },
    turn({ text, index, state, workspace, env, timeoutSec }) {
      state.claudeSession ||= randomUUID();
      const args = claudeArgs({
        model,
        sources: plugins,
        sessionId: state.claudeSession,
        resume: index > 0,
        budget: process.env.EVAL_MAX_BUDGET_USD,
      });
      // A parent Claude Code session's markers would make this run a nested one.
      const childEnv = { ...env };
      for (const key of Object.keys(childEnv)) if (['CLAUDECODE', 'CLAUDE_PID', 'CLAUDE_EFFORT'].includes(key) || (key.startsWith('CLAUDE_CODE_') && key !== 'CLAUDE_CODE_OAUTH_TOKEN')) delete childEnv[key];
      // The prompt goes on stdin, so a prompt that starts with a dash is not a flag.
      return spawnSync(BIN, args, {
        cwd: workspace,
        env: childEnv,
        input: text,
        encoding: 'utf8',
        maxBuffer: 256 * 1024 * 1024,
        timeout: timeoutSec * 1000,
      });
    },
    parse(stdout) {
      return parseClaudeCode(stdout);
    },
    describe() {
      return { claude: BIN, settingSources: 'project,local', mcp: 'none (--strict-mcp-config)' };
    },
  };
}

export default class ClaudeCodeProvider {
  constructor(options = {}) {
    this.config = options.config || {};
  }

  id() {
    return 'claude-code-run';
  }

  async callApi(prompt, context) {
    return runSession(claudeCodeClient({ ...this.config, ...(context?.providerConfig || {}) }), prompt, context);
  }
}
