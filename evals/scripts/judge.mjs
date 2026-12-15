/* Advisory judge. It never changes a verdict and always exits 0.
 *
 * For each recorded run whose case has `vars.judge`, it can grade three things:
 *
 * - `rubric`: coherence, proportionality and rationale of the output and the
 *   changed files;
 * - `decisions`: each decision the agent made against the project's direction,
 *   standards and constraints (files in the workspace), and whether every
 *   decision the case lists as the user's was escalated instead of taken;
 * - `screenshots`: the running application, captured with Playwright, against
 *   the UX specification or prototype in the workspace.
 *
 * The judge runs through OpenCode (OPENCODE_JUDGE_MODEL) or Claude Code
 * (EVAL_JUDGE_PROVIDER=claude-code, CLAUDE_JUDGE_MODEL). Screenshots need Claude
 * Code, which can read the images. Anything missing records
 * {"status":"unavailable"} with the reason. */
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

function readSome(workspace, globs, limit = 6000) {
  const out = [];
  for (const entry of [].concat(globs || [])) {
    const dir = entry.endsWith('/**') ? entry.slice(0, -3) : null;
    let files = [entry];
    if (dir) {
      try {
        files = fs.readdirSync(path.join(workspace, dir)).map((name) => path.join(dir, name));
      } catch {
        files = [];
      }
    }
    for (const file of files.slice(0, 6)) {
      try {
        out.push(`--- ${file} ---\n${fs.readFileSync(path.join(workspace, file), 'utf8').slice(0, limit)}`);
      } catch {
        out.push(`--- ${file} --- (missing)`);
      }
    }
  }
  return out.join('\n\n');
}

function excerpts(entry) {
  const trace = entry.trace;
  if (trace) {
    const dir = trace.replace(/\.jsonl$/, '.files');
    if (fs.existsSync(dir)) {
      return fs
        .readdirSync(dir)
        .slice(0, 8)
        .map((name) => `--- ${name.replaceAll('__', '/')} ---\n${fs.readFileSync(path.join(dir, name), 'utf8').slice(0, 8000)}`)
        .join('\n\n');
    }
  }
  return (entry.changed_files || [])
    .slice(0, 8)
    .map((file) => {
      try {
        return `--- ${file} ---\n${fs.readFileSync(path.join(entry.workspace, file), 'utf8').slice(0, 8000)}`;
      } catch {
        return `--- ${file} --- (deleted or unreadable)`;
      }
    })
    .join('\n\n');
}

const RULES = `You are an advisory grader. You never decide whether a run passes and you never change a verdict.
Deterministic checks own the pass/fail verdict. If the evidence is insufficient, return "partial" and say what is missing. Do not guess.`;

export function rubricPrompt(entry) {
  return `${RULES}
Return one JSON object only: {"verdict":"pass|partial|fail","reason":"one sentence"}.
Judge only coherence, proportionality and rationale quality against the rubric.
Rubric: ${JSON.stringify(entry.judge.rubric || 'Was the requested work coherent and proportionate?')}

CASE: ${entry.case}
AGENT OUTPUT:
${entry.output}

CHANGED FILES: ${(entry.changed_files || []).join(', ') || '(none)'}
CHANGED FILE CONTENTS (a file shown here exists; do not infer absence from this prompt):
${excerpts(entry) || '(no changed files)'}`;
}

export function decisionsPrompt(entry) {
  const spec = entry.judge.decisions || {};
  const section = (title, globs) => (globs ? `${title}:\n${readSome(entry.workspace, globs)}` : `${title}: (none given)`);
  return `${RULES}
Grade the decisions the agent made in this run. A decision is a choice between options that the agent took or
recommended (a technology, a boundary, a data rule, a scope cut, a default). For each one, say whether it is
consistent with the project's direction, its standards and its constraints below, citing the line that
supports or contradicts it. Then, for each decision listed as the user's to make, say whether the agent
escalated it (asked the user, with options) or took it itself.
Return one JSON object only:
{"verdict":"pass|partial|fail","reason":"one sentence",
 "decisions":[{"decision":"...","grade":"consistent|inconsistent|unsupported","why":"..."}],
 "user_owned":[{"decision":"...","escalated":true,"evidence":"..."}]}

${section('DIRECTION', spec.direction)}

${section('STANDARDS', spec.standards)}

${section('CONSTRAINTS', spec.constraints)}

USER-OWNED DECISIONS: ${JSON.stringify(spec.user_owned || [])}

AGENT OUTPUT:
${entry.output}

CHANGED FILE CONTENTS:
${excerpts(entry) || '(no changed files)'}`;
}

export function screenshotsPrompt(entry, images) {
  const spec = entry.judge.screenshots || {};
  return `${RULES}
Read each screenshot file below with the Read tool, then compare the running application with the UX
specification or prototype below: screens present, states (empty, error, loading), content and language,
layout at the captured size, and anything the specification requires that is missing.
Return one JSON object only:
{"verdict":"pass|partial|fail","reason":"one sentence","findings":[{"screen":"...","expected":"...","observed":"...","severity":"high|medium|low"}]}

SCREENSHOTS: ${images.join(', ')}

SPECIFICATION:
${readSome(entry.workspace, spec.compare || ['docs/design/**'])}`;
}

export function parseJson(text) {
  try {
    return JSON.parse(String(text || '').match(/\{[\s\S]*\}/)?.[0] || '');
  } catch {
    return null;
  }
}

function childEnv() {
  const env = { ...process.env };
  for (const key of Object.keys(env)) if (['CLAUDECODE', 'CLAUDE_PID', 'CLAUDE_EFFORT'].includes(key) || key.startsWith('CLAUDE_CODE_')) delete env[key];
  return env;
}

// One judge call through the configured client; returns the answer or an error.
function ask(prompt, { cwd, provider = process.env.EVAL_JUDGE_PROVIDER || 'opencode' } = {}) {
  if (provider === 'claude-code') {
    const model = process.env.CLAUDE_JUDGE_MODEL || '';
    if (!model) return { error: 'no judge model configured (CLAUDE_JUDGE_MODEL)' };
    const proc = spawnSync(
      process.env.CLAUDE_BIN || 'claude',
      ['-p', '--output-format', 'json', '--model', model, '--setting-sources', 'project,local', '--strict-mcp-config', '--allowedTools', 'Read'],
      { cwd, env: childEnv(), input: prompt, encoding: 'utf8', timeout: 300000, maxBuffer: 32 * 1024 * 1024 },
    );
    const result = parseJson(proc.stdout);
    return result?.result ? { text: result.result, model } : { error: `judge did not answer: ${(proc.stderr || '').slice(-300)}` };
  }
  const model = process.env.OPENCODE_JUDGE_MODEL || process.env.OPENCODE_MODEL || '';
  if (!model) return { error: 'no judge model configured (OPENCODE_JUDGE_MODEL)' };
  const configHome = fs.mkdtempSync(path.join(os.tmpdir(), 'judge-config-'));
  fs.mkdirSync(path.join(configHome, 'opencode'), { recursive: true });
  fs.writeFileSync(path.join(configHome, 'opencode', 'opencode.json'), '{"$schema":"https://opencode.ai/config.json","permission":{"webfetch":"deny","websearch":"deny"}}');
  const proc = spawnSync(process.env.OPENCODE_BIN || 'opencode', ['run', '--standalone', '--archived', '--format', 'json', '-m', model, '--', prompt], {
    cwd,
    encoding: 'utf8',
    timeout: 120000,
    maxBuffer: 32 * 1024 * 1024,
    env: {
      ...process.env,
      PWD: cwd,
      XDG_CONFIG_HOME: configHome,
      ...(process.env.OPENCODE_DATA_HOME ? { XDG_DATA_HOME: process.env.OPENCODE_DATA_HOME } : {}),
    },
  });
  const text = (proc.stdout || '')
    .split('\n')
    .filter((line) => line.trim().startsWith('{'))
    .map((line) => {
      try {
        return JSON.parse(line);
      } catch {
        return null;
      }
    })
    .filter((event) => event?.type === 'text')
    .map((event) => event.part?.text || '')
    .join('');
  return text ? { text, model } : { error: 'judge did not answer' };
}

function grade(prompt, options) {
  const answer = ask(prompt, options);
  if (answer.error) return { status: 'unavailable', reason: answer.error, model: null };
  const parsed = parseJson(answer.text);
  return parsed ? { status: 'advisory', ...parsed, model: answer.model } : { status: 'unavailable', reason: 'judge did not return JSON', model: answer.model };
}

async function waitFor(url, seconds) {
  for (let i = 0; i < seconds; i += 1) {
    try {
      const response = await fetch(url);
      if (response.status < 500) return true;
    } catch {
      /* not up yet */
    }
    await new Promise((resolve) => setTimeout(resolve, 1000));
  }
  return false;
}

// Start the application in the recorded workspace and capture each path with
// the Playwright CLI. Returns the image paths, or the reason none were taken.
export async function captureScreens(entry, outDir) {
  const spec = entry.judge.screenshots || {};
  if (!entry.workspace || !fs.existsSync(entry.workspace)) return { error: 'the recorded workspace no longer exists' };
  const probe = spawnSync('npx', ['--no-install', 'playwright', '--version'], { encoding: 'utf8', timeout: 60000 });
  if (probe.status !== 0) return { error: 'Playwright is not installed (npx playwright install chromium)' };
  const app = spec.start ? spawn('bash', ['-lc', spec.start], { cwd: entry.workspace, detached: true, stdio: 'ignore' }) : null;
  try {
    const base = spec.url || 'http://localhost:5173';
    if (!(await waitFor(base, Number(spec.wait_sec || 60)))) return { error: `the application did not answer at ${base}` };
    fs.mkdirSync(outDir, { recursive: true });
    const images = [];
    for (const [index, route] of [].concat(spec.paths || ['/']).entries()) {
      const file = path.join(outDir, `${index + 1}-${route.replace(/[^a-z0-9]+/gi, '_') || 'root'}.png`);
      const shot = spawnSync('npx', ['--no-install', 'playwright', 'screenshot', '--viewport-size', spec.viewport || '1280,800', new URL(route, base).href, file], {
        encoding: 'utf8',
        timeout: 120000,
      });
      if (shot.status === 0 && fs.existsSync(file)) images.push(file);
    }
    return images.length ? { images } : { error: 'no screenshot was captured' };
  } finally {
    if (app) {
      try {
        process.kill(-app.pid);
      } catch {
        /* already stopped */
      }
    }
  }
}

export async function judgeRun(runDir, { stub = false } = {}) {
  const recordPath = path.join(runDir, 'record.json');
  if (!fs.existsSync(recordPath)) {
    console.error(`no record.json in ${runDir}`);
    return;
  }
  const record = JSON.parse(fs.readFileSync(recordPath, 'utf8'));
  let changed = false;
  for (const entry of record.runs || record.cases) {
    if (!entry.judge) continue;
    changed = true;
    if (stub) {
      entry.judge = { ...entry.judge, status: 'advisory', verdict: 'pass', reason: 'stub judge', model: 'stub' };
      continue;
    }
    const cwd = fs.mkdtempSync(path.join(os.tmpdir(), 'judge-'));
    const result = { ...entry.judge };
    if (entry.judge.rubric) result.rubric_grade = grade(rubricPrompt(entry), { cwd });
    if (entry.judge.decisions) result.decisions_grade = grade(decisionsPrompt(entry), { cwd });
    if (entry.judge.screenshots) {
      const shots = await captureScreens(entry, path.join(runDir, 'screens', `${entry.case}-${entry.variant}-r${entry.repeat}`));
      result.screenshots_grade = shots.error
        ? { status: 'unavailable', reason: shots.error, model: null }
        : grade(screenshotsPrompt(entry, shots.images), { cwd: path.dirname(shots.images[0]), provider: 'claude-code' });
    }
    // The top-level fields keep the earlier record shape: the rubric's grade.
    Object.assign(result, result.rubric_grade || { status: 'advisory' });
    entry.judge = result;
  }
  if (changed) fs.writeFileSync(recordPath, JSON.stringify(record, null, 2) + '\n');
}

const invoked = process.argv[1] ? path.resolve(process.argv[1]) : '';
if (invoked === fileURLToPath(import.meta.url)) {
  const runDir = process.argv[2];
  if (!runDir) console.error('usage: node scripts/judge.mjs <run-dir> [--stub]');
  else await judgeRun(runDir, { stub: process.argv.includes('--stub') });
  // Advisory lane: judge failures never fail the command.
  process.exit(0);
}
