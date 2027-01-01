/* What both client providers share: the copied workspace, bundle resolution,
 * the turn loop with the conversation driver, workspace snapshots, per-turn
 * usage and the trace files. A client supplies how to run one turn and how to
 * parse its output. */
import { spawnSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { resolveBundles } from '../scripts/bundles.mjs';
import { loadedSkills } from '../assertions/trigger.mjs';
import { documentStatuses, nextUserMessage, statusChanges } from './driver.mjs';
import { agentGitEnv, configureIdentity, initRepository } from './git.mjs';

export const EVALS_ROOT = path.resolve(new URL('..', import.meta.url).pathname);
export const REPO_ROOT = path.resolve(EVALS_ROOT, '..');

// A built collection keeps relative resources and the Claude Code plugin
// manifest; a source tree works for OpenCode smoke runs only.
export function bundlesRoot() {
  if (process.env.EVAL_SKILLS_DIR) return path.resolve(process.env.EVAL_SKILLS_DIR);
  const built = path.join(EVALS_ROOT, '.bundle');
  if (fs.existsSync(built)) return built;
  return path.join(REPO_ROOT, 'plugins');
}

export function bundleDirs(bundles) {
  const root = bundlesRoot();
  return resolveBundles(bundles).map((bundle) => path.join(root, bundle));
}

const IGNORED = new Set(['.git', 'node_modules', '__pycache__', '.pytest_cache', '.venv', 'venv', '.mypy_cache']);

function walk(dir, base = dir) {
  const found = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (IGNORED.has(entry.name) || entry.name.endsWith('.pyc')) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) found.push(...walk(full, base));
    else if (entry.isFile()) {
      found.push({
        path: path.relative(base, full).split(path.sep).join('/'),
        hash: createHash('sha256').update(fs.readFileSync(full)).digest('hex'),
      });
    }
  }
  return found;
}

export function snapshot(dir) {
  return new Map(walk(dir).map((file) => [file.path, file.hash]));
}

export function diffSnapshots(before, after) {
  const changed = [];
  for (const [file, hash] of after) if (!before.has(file) || before.get(file) !== hash) changed.push(file);
  for (const file of before.keys()) if (!after.has(file)) changed.push(file);
  return changed.sort();
}

export function safe(name) {
  return String(name || 'case').replace(/[^a-zA-Z0-9._-]+/g, '_');
}

function writeTrace(id, stdout, stderr, metadata, excerpts) {
  const traceDir = process.env.EVAL_TRACE_DIR;
  if (!traceDir) return null;
  fs.mkdirSync(traceDir, { recursive: true });
  const base = safe(id);
  fs.writeFileSync(path.join(traceDir, `${base}.jsonl`), stdout || '');
  if (stderr) fs.writeFileSync(path.join(traceDir, `${base}.stderr.log`), stderr);
  fs.writeFileSync(path.join(traceDir, `${base}.meta.json`), JSON.stringify(metadata, null, 2) + '\n');
  if (excerpts.length) {
    const dir = path.join(traceDir, `${base}.files`);
    fs.mkdirSync(dir, { recursive: true });
    for (const { file, body } of excerpts) fs.writeFileSync(path.join(dir, safe(file.replaceAll('/', '__'))), body);
  }
  return path.join(traceDir, `${base}.jsonl`);
}

// The environment of the agent process: the git sanitizer applied last, so
// nothing a client adds can reintroduce a GIT_* variable, and a HOME inside the
// run so personal skills, settings and git configuration do not leak in. CONDITOR_*
// overrides in the caller's shell do not reach the agent; a client may set its own.
export function agentEnv(base, { workspace, home = null, extra = {} }) {
  const inherited = Object.fromEntries(Object.entries(base).filter(([key]) => !key.startsWith('CONDITOR_')));
  const env = agentGitEnv({ ...inherited, PWD: workspace, ...extra });
  if (home) env.HOME = home;
  return env;
}

function addUsage(total, part) {
  for (const [model, row] of Object.entries(part || {})) {
    const into = total[model] || { input: 0, output: 0, cache_read: 0, cache_write: 0, cost_usd: 0 };
    for (const key of Object.keys(into)) into[key] += row[key] || 0;
    total[model] = into;
  }
  return total;
}

/* client: {
 *   name, version, model,
 *   check(sources) -> error string or null,
 *   prepare({ runRoot, workspace, sources }) -> env additions,
 *   turn({ text, index, state, workspace, env, timeoutSec }) -> spawnSync result,
 *   parse(stdout) -> transcript (see transcript.mjs),
 *   describe() -> extra metadata }
 */
export async function runSession(client, prompt, context) {
  const vars = context?.vars || {};
  const id = vars.id || context?.test?.description || 'case';
  const fixture = path.resolve(EVALS_ROOT, vars.fixture || 'fixtures/empty');
  const started = Date.now();
  // Workspaces stay outside the repository: Claude Code would otherwise load the
  // repository's own CLAUDE.md and settings from a parent directory.
  const runRoot = fs.mkdtempSync(path.join(os.tmpdir(), 'skill-eval-'));
  const workspace = path.join(runRoot, 'workspace');
  fs.cpSync(fixture, workspace, { recursive: true });

  // The baseline variant runs the same case with no Conditor skills.
  const variant = process.env.EVAL_VARIANT === 'baseline' ? 'baseline' : 'conditor';
  const repeat = Number(process.env.EVAL_REPEAT || 1);
  const sources = variant === 'baseline' ? [] : bundleDirs(vars.bundles);
  const problem = client.check(sources);
  if (problem) {
    fs.rmSync(runRoot, { recursive: true, force: true });
    return {
      error: problem,
      metadata: { caseId: id, provider: client.name, variant, repeat, exitCode: null, skills: sources, changedFiles: [], toolCalls: [] },
    };
  }
  // Conditor runs in a project switched on with /letsgo, unless the case tests one that is
  // not (`vars.switched_on: false`) or the fixture brings its own `.conditor.md`.
  const marker = path.join(workspace, '.conditor.md');
  if (variant === 'conditor' && vars.switched_on !== false && !fs.existsSync(marker)) {
    fs.writeFileSync(marker, '# Conditor\n\nprocess: on\n');
  }
  // A case that checks commits or branches sets `vars.git: true`.
  const gitBase = vars.git ? initRepository(workspace) : null;
  if (vars.git) configureIdentity(workspace);
  // The agent's HOME is empty unless EVAL_REAL_HOME=1 keeps the user's own.
  const home = process.env.EVAL_REAL_HOME === '1' ? null : path.join(runRoot, 'home');
  if (home) fs.mkdirSync(home, { recursive: true });
  const env = agentEnv(process.env, { workspace, home, extra: client.prepare({ runRoot, workspace, sources, home }) });
  const caseBudget = Number(process.env.EVAL_MAX_CASE_USD || 0);
  const timeoutSec = Number(vars.timeout_sec || 300);

  const before = snapshot(workspace);
  let statuses = documentStatuses(workspace);
  const turns = [];
  const stdouts = [];
  const stderrs = [];
  const state = { runRoot, caseId: id, sessionId: null };
  let result = { status: null, signal: null };
  let message = { text: prompt, reply: { id: 'prompt', accepts: false } };
  while (message) {
    const index = turns.length;
    const turnStarted = Date.now();
    const turnBefore = index === 0 ? before : snapshot(workspace);
    result = client.turn({ text: message.text, index, state, workspace, env, timeoutSec });
    stdouts.push(result.stdout || '');
    if (result.stderr) stderrs.push(result.stderr);
    const parsed = client.parse(result.stdout || '');
    if (parsed.sessionId) state.sessionId = parsed.sessionId;
    // A client can exit 0 with an error result (Claude Code over its budget).
    if (parsed.isError && result.status === 0) result = { ...result, status: 1 };
    const nowStatuses = documentStatuses(workspace);
    turns.push({
      turn: index + 1,
      prompt: message.text.slice(0, 2000),
      reply: message.reply,
      exitCode: result.status,
      output: parsed.text,
      toolCalls: parsed.toolCalls,
      loadedSkills: [...loadedSkills(parsed.toolCalls)].sort(),
      changedFiles: diffSnapshots(turnBefore, snapshot(workspace)),
      statusChanges: statusChanges(statuses, nowStatuses),
      tokens: { ...parsed.tokens, total: parsed.tokens.input + parsed.tokens.output },
      cost: parsed.cost,
      usageByModel: parsed.usageByModel,
      inventory: parsed.inventory || undefined,
      durationMs: Date.now() - turnStarted,
    });
    statuses = nowStatuses;
    if (result.status !== 0) break;
    const spent = turns.reduce((sum, turn) => sum + (turn.cost || 0), 0);
    if (caseBudget > 0 && spent > caseBudget) {
      result = { ...result, status: 1, stderr: `${result.stderr || ''}\ncase budget exceeded: $${spent.toFixed(2)} > $${caseBudget}` };
      break;
    }
    message = nextUserMessage(vars, turns);
  }

  const text = turns.length > 1 ? turns.map((turn) => `[turn ${turn.turn}]\n${turn.output}`).join('\n\n') : turns[0].output;
  const toolCalls = turns.flatMap((turn) => turn.toolCalls);
  const cost = turns.reduce((sum, turn) => sum + (turn.cost || 0), 0);
  const tokens = turns.reduce(
    (acc, turn) => ({ input: acc.input + turn.tokens.input, output: acc.output + turn.tokens.output }),
    { input: 0, output: 0 },
  );
  const usageByModel = turns.reduce((acc, turn) => addUsage(acc, turn.usageByModel), {});
  const changed = diffSnapshots(before, snapshot(workspace));
  const excerpts = changed.slice(0, 12).map((file) => {
    try {
      return { file, body: fs.readFileSync(path.join(workspace, file), 'utf8').slice(0, 8000) };
    } catch {
      return { file, body: '(deleted or binary)' };
    }
  });

  const metadata = {
    caseId: id,
    provider: client.name,
    variant,
    repeat,
    exitCode: result.status,
    signal: result.signal,
    timedOut: result.signal === 'SIGTERM' && result.status === null,
    durationMs: Date.now() - started,
    model: client.model,
    version: client.version,
    build: process.env.EVAL_BUILD || 'working-tree',
    ...client.describe(),
    skills: sources,
    workingDir: workspace,
    gitBase,
    changedFiles: changed,
    toolCalls,
    loadedSkills: [...loadedSkills(toolCalls)].sort(),
    usageByModel,
    inventory: turns[0]?.inventory || null,
    turns: turns.map(({ inventory, ...turn }) => turn),
    stderr: stderrs.join('\n').slice(-4000),
  };
  metadata.trace = writeTrace(id, stdouts.join(''), stderrs.join('\n'), metadata, excerpts);

  return {
    output: text.trim() ? text : '(no final text)',
    error:
      result.status === 0
        ? undefined
        : `${client.name} exited ${result.status}${result.signal ? ` (${result.signal})` : ''}: ${(result.stderr || '').slice(-800)}`,
    cost,
    tokenUsage: { total: tokens.input + tokens.output, prompt: tokens.input, completion: tokens.output },
    metadata,
  };
}

export function binaryVersion(bin) {
  try {
    const out = spawnSync(bin, ['--version'], { encoding: 'utf8', timeout: 20000 });
    return (out.stdout || '').trim().split('\n').pop() || 'unknown';
  } catch {
    return 'unknown';
  }
}
