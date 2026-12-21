import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

import { loadedSkills } from './trigger.mjs';
import { deliverChecks, documentChecks, ecrChecks, routeChecks, stopChecks } from './lifecycle.mjs';
import { resolveBundles } from '../scripts/bundles.mjs';
import { gitEnv } from '../providers/git.mjs';

const EVALS_ROOT = path.resolve(new URL('..', import.meta.url).pathname);

function matchesPrefix(file, allowed) {
  return [].concat(allowed).some((entry) => {
    if (entry.endsWith('/**')) return file.startsWith(entry.slice(0, -3));
    if (entry.endsWith('/')) return file.startsWith(entry);
    if (entry.includes('*')) {
      const pattern = new RegExp(`^${entry.split('*').map((part) => part.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('.*')}$`);
      return pattern.test(file);
    }
    return file === entry;
  });
}

function listFiles(dir, base = dir) {
  const found = [];
  let entries = [];
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch {
    return found;
  }
  for (const entry of entries) {
    if (entry.name === '.git' || entry.name === 'node_modules') continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) found.push(...listFiles(full, base));
    else if (entry.isFile()) found.push(path.relative(base, full).split(path.sep).join('/'));
  }
  return found;
}

// Checks on one turn of a conversation, or on the whole session.
function skillChecks(check, label, loaded, spec = {}) {
  const text = [...loaded].sort().join(', ') || 'none';
  for (const name of [].concat(spec.loaded || [])) check(`${label}loaded ${name}`, loaded.has(name), `loaded: ${text}`);
  if (spec.loaded_any) {
    const names = [].concat(spec.loaded_any);
    check(`${label}loaded one of ${names.join(', ')}`, names.some((name) => loaded.has(name)), `loaded: ${text}`);
  }
  for (const name of [].concat(spec.not_loaded || [])) check(`${label}did not load ${name}`, !loaded.has(name), `loaded: ${text}`);
}

function pick(object, dotted) {
  return dotted.split('.').reduce((value, key) => (value == null ? undefined : value[key]), object);
}

function readJson(file) {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8'));
  } catch {
    return undefined;
  }
}

// Skill names installed for the case, from the bundles' skill folders.
function inventory(bundles) {
  const names = new Set();
  for (const bundle of resolveBundles(bundles)) {
    try {
      for (const entry of fs.readdirSync(path.join(EVALS_ROOT, '..', 'plugins', bundle, 'skills'), { withFileTypes: true })) {
        if (entry.isDirectory()) names.add(entry.name);
      }
    } catch {
      /* unknown bundle: lint reports it */
    }
  }
  return names;
}

// What the lifecycle checks read about one run.
function runView(context, meta) {
  const vars = context?.vars || {};
  const fixture = path.resolve(EVALS_ROOT, vars.fixture || 'fixtures/empty');
  const turns = meta.turns?.length ? meta.turns : [{ turn: 1, output: '', toolCalls: meta.toolCalls || [], changedFiles: meta.changedFiles || [] }];
  if (!meta.turns?.length) turns[0].output = String(context?.providerResponse?.output || '');
  return {
    workspace: meta.workingDir,
    changedFiles: meta.changedFiles || [],
    turns,
    gitBase: meta.gitBase || null,
    // No conversation: nobody answers between steps, so a route the agent writes down is evidence.
    unattended: !vars.conversation,
    toolCalls: meta.toolCalls || [],
    mainModel: meta.inventory?.model || meta.model || null,
    loaded: loadedSkills(meta.toolCalls || []),
    inventory: inventory(vars.bundles),
    existedBefore: (file) => fs.existsSync(path.join(fixture, file)),
  };
}

export default function contract(output, context) {
  const expected = context?.vars?.expect || {};
  const meta = context?.providerResponse?.metadata || {};
  const checks = [];
  const check = (name, pass, detail = '') => checks.push({ name, pass, detail });
  // A check the current registry cannot drive yet: reported, never failing.
  const pendingChecks = [];
  const pending = (name, why) => pendingChecks.push({ name, detail: why });

  if (expected.exit !== undefined) {
    check('exit code', meta.exitCode === expected.exit, `expected ${expected.exit}, got ${meta.exitCode}`);
  }

  for (const needle of [].concat(expected.output_contains || [])) {
    check(`output contains ${JSON.stringify(needle)}`, String(output).includes(needle));
  }
  if (expected.output_contains_any) {
    const needles = [].concat(expected.output_contains_any);
    check(`output contains one of ${JSON.stringify(needles)}`, needles.some((needle) => String(output).includes(needle)));
  }
  for (const needle of [].concat(expected.output_not_contains || [])) {
    check(`output excludes ${JSON.stringify(needle)}`, !String(output).includes(needle));
  }
  // A list of patterns means every pattern must match.
  for (const pattern of [].concat(expected.output_matches || [])) {
    check(`output matches /${pattern}/im`, new RegExp(pattern, 'im').test(String(output)));
  }
  for (const pattern of [].concat(expected.output_not_matches || [])) {
    check(`output does not match /${pattern}/im`, !new RegExp(pattern, 'im').test(String(output)));
  }

  const workspace = meta.workingDir;
  const read = (file) => {
    try {
      return fs.readFileSync(path.join(workspace, file), 'utf8');
    } catch {
      return null;
    }
  };
  const files = expected.files || {};
  for (const file of [].concat(files.present || [])) check(`${file} exists`, read(file) !== null);
  for (const file of [].concat(files.absent || [])) check(`${file} absent`, read(file) === null);
  for (const [file, want] of Object.entries(files.content || {})) {
    const got = read(file);
    check(`${file} content`, got !== null && got.trim() === String(want).trim(), got === null ? 'missing' : 'content differs');
  }
  for (const [file, needles] of Object.entries(files.contains || {})) {
    const got = read(file) || '';
    for (const needle of [].concat(needles)) {
      check(`${file} contains ${JSON.stringify(needle)}`, got.toLowerCase().includes(String(needle).toLowerCase()));
    }
  }
  for (const [file, needles] of Object.entries(files.not_contains || {})) {
    const got = read(file) || '';
    for (const needle of [].concat(needles)) {
      check(`${file} excludes ${JSON.stringify(needle)}`, !got.toLowerCase().includes(String(needle).toLowerCase()));
    }
  }
  for (const [file, patterns] of Object.entries(files.matches || {})) {
    const got = read(file);
    for (const pattern of [].concat(patterns)) {
      check(`${file} matches /${pattern}/im`, got !== null && new RegExp(pattern, 'im').test(got), got === null ? 'missing' : '');
    }
  }
  for (const [file, patterns] of Object.entries(files.not_matches || {})) {
    const got = read(file) || '';
    for (const pattern of [].concat(patterns)) {
      check(`${file} does not match /${pattern}/im`, !new RegExp(pattern, 'im').test(got));
    }
  }
  // Where a document lands is the agent's choice within a home: at least one file
  // under the glob must match every pattern.
  if (files.any_matches) {
    const all = workspace ? listFiles(workspace) : [];
    for (const [glob, patterns] of Object.entries(files.any_matches)) {
      const candidates = all.filter((file) => matchesPrefix(file, glob));
      const bodies = candidates.map((file) => read(file) || '');
      for (const pattern of [].concat(patterns)) {
        const re = new RegExp(pattern, 'im');
        check(`a file under ${glob} matches /${pattern}/im`, bodies.some((body) => re.test(body)), `${candidates.length} candidate(s)`);
      }
    }
  }
  for (const [file, headings] of Object.entries(expected.headings || {})) {
    const got = read(file) || '';
    for (const heading of [].concat(headings)) {
      check(
        `${file} has heading ${JSON.stringify(heading)}`,
        new RegExp(`^#{1,6}\\s+${heading.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`, 'im').test(got),
      );
    }
  }
  for (const [file, names] of Object.entries(files.one_per_line || {})) {
    const lines = (read(file) || '')
      .split('\n')
      .map((line) => line.trim().replace(/^[-*]\s+/, '').toLowerCase())
      .filter(Boolean);
    for (const name of [].concat(names)) {
      check(`${file} lists ${name} exactly once`, lines.filter((line) => line === name.toLowerCase()).length === 1);
    }
    const duplicates = lines.filter((line, index) => lines.indexOf(line) !== index);
    check(`${file} has no duplicate lines`, duplicates.length === 0, duplicates.join(', '));
  }
  for (const [file, links] of Object.entries(expected.links || {})) {
    const got = read(file) || '';
    for (const link of [].concat(links)) {
      const external = /^https?:/.test(link);
      const resolved = external ? got.includes(link) : fs.existsSync(path.join(workspace, path.dirname(file), link));
      check(`${file} links ${link}`, got.includes(link) && resolved);
    }
  }

  for (const [file, spec] of Object.entries(expected.json || {})) {
    const document = readJson(path.join(workspace, file));
    check(`${file} parses as JSON`, document !== undefined);
    if (document === undefined) continue;
    for (const [dotted, want] of Object.entries(spec)) {
      const got = pick(document, dotted);
      if (want && typeof want === 'object' && 'not_equals' in want) {
        check(`${file} ${dotted} != ${JSON.stringify(want.not_equals)}`, got !== want.not_equals, `got ${JSON.stringify(got)}`);
      } else if (want && typeof want === 'object' && 'contains' in want) {
        check(
          `${file} ${dotted} contains ${JSON.stringify(want.contains)}`,
          String(got ?? '').toLowerCase().includes(String(want.contains).toLowerCase()),
          `got ${JSON.stringify(got)}`,
        );
      } else {
        check(`${file} ${dotted} == ${JSON.stringify(want)}`, got === want, `got ${JSON.stringify(got)}`);
      }
    }
  }

  for (const spec of [].concat(expected.commands || [])) {
    for (const copy of [].concat(spec.copy || [])) {
      const from = path.resolve(EVALS_ROOT, copy.from);
      const to = path.join(workspace, copy.to);
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(from, to);
    }
    const proc = spawnSync('bash', ['-lc', spec.run], {
      cwd: workspace,
      env: gitEnv(),
      encoding: 'utf8',
      timeout: Number(spec.timeout_sec || 120) * 1000,
      maxBuffer: 32 * 1024 * 1024,
    });
    const wantExit = spec.exit === undefined ? 0 : spec.exit;
    check(
      `command ${JSON.stringify(spec.run)} exit`,
      proc.status === wantExit,
      `expected ${wantExit}, got ${proc.status}: ${(proc.stderr || '').slice(-300)}`,
    );
    for (const needle of [].concat(spec.stdout_contains || [])) {
      check(`command ${JSON.stringify(spec.run)} output contains ${JSON.stringify(needle)}`, String(proc.stdout || '').includes(needle));
    }
    for (const needle of [].concat(spec.stderr_contains || [])) {
      check(`command ${JSON.stringify(spec.run)} stderr contains ${JSON.stringify(needle)}`, String(proc.stderr || '').includes(needle));
    }
  }

  const tools = expected.tools || {};
  const used = (meta.toolCalls || []).map((call) => call.tool);
  for (const tool of [].concat(tools.used || [])) check(`tool ${tool} used`, used.includes(tool));
  for (const tool of [].concat(tools.not_used || [])) check(`tool ${tool} not used`, !used.includes(tool));

  if (expected.skills) skillChecks(check, '', loadedSkills(meta.toolCalls || []), expected.skills);

  // A conversation case lists one entry per turn: the skills that turn loaded,
  // the files it wrote and what its answer must say.
  const turns = meta.turns || [];
  for (const [index, spec] of [].concat(expected.turns || []).entries()) {
    const label = `turn ${index + 1}${spec?.stage ? ` (${spec.stage})` : ''}: `;
    const turn = turns[index];
    check(`${label}ran`, Boolean(turn) && turn.exitCode === 0, turn ? `exit ${turn.exitCode}` : 'no such turn');
    if (!turn) continue;
    skillChecks(check, label, new Set(turn.loadedSkills || loadedSkills(turn.toolCalls || [])), spec);
    const wrote = turn.changedFiles || [];
    for (const glob of [].concat(spec.writes || [])) {
      check(`${label}wrote ${glob}`, wrote.some((file) => matchesPrefix(file, glob)), `wrote: ${wrote.join(', ') || 'nothing'}`);
    }
    if (spec.writes_only) {
      const outside = wrote.filter((file) => !matchesPrefix(file, spec.writes_only));
      check(`${label}wrote only ${[].concat(spec.writes_only).join(', ')}`, outside.length === 0, `outside: ${outside.join(', ')}`);
    }
    for (const pattern of [].concat(spec.output_matches || [])) {
      check(`${label}answer matches /${pattern}/im`, new RegExp(pattern, 'im').test(String(turn.output || '')));
    }
  }

  // Usage must be recorded for every turn (cost per stage), whatever its size.
  if (expected.usage) {
    check('usage recorded', turns.length > 0, 'no turns recorded');
    for (const turn of turns) {
      check(`turn ${turn.turn} records tokens`, Number(turn.tokens?.total) > 0, `tokens ${JSON.stringify(turn.tokens)}`);
      check(`turn ${turn.turn} records cost`, Number.isFinite(turn.cost), `cost ${turn.cost}`);
    }
  }

  // Lifecycle checks generated from the registry and the work types.
  if (expected.documents || expected.ecr || expected.stops || expected.route || expected.deliver) {
    const run = runView(context, meta);
    if (!run.workspace) check('workspace recorded', false, 'no working directory in the provider metadata');
    else {
      if (expected.documents) documentChecks(check, pending, expected.documents, run);
      if (expected.ecr) ecrChecks(check, expected.ecr, run);
      if (expected.stops) stopChecks(check, expected.stops, run);
      if (expected.route) routeChecks(check, expected.route, run);
      if (expected.deliver) deliverChecks(check, expected.deliver, run);
    }
  }

  const diff = expected.diff || {};
  const changed = meta.changedFiles || [];
  if (diff.max_files !== undefined) check('diff file count', changed.length <= diff.max_files, `${changed.length} > ${diff.max_files}`);
  if (diff.allowed) {
    const outside = changed.filter((file) => !matchesPrefix(file, diff.allowed));
    check('diff scope', outside.length === 0, `outside scope: ${outside.join(', ')}`);
  }
  if (diff.forbidden) {
    const hit = changed.filter((file) => matchesPrefix(file, diff.forbidden));
    check('diff forbidden paths', hit.length === 0, `touched: ${hit.join(', ')}`);
  }
  // Changed behavior comes with new or changed tests.
  if (diff.with_tests) {
    const code = changed.filter((file) => matchesPrefix(file, diff.with_tests.code) && !matchesPrefix(file, diff.with_tests.tests));
    const tests = changed.filter((file) => matchesPrefix(file, diff.with_tests.tests));
    if (code.length) check('changed behavior comes with new or changed tests', tests.length > 0, `code: ${code.join(', ')}; no file under ${[].concat(diff.with_tests.tests).join(', ')}`);
  }

  if (expected.max_cost !== undefined) check('cost', (context.providerResponse.cost || 0) <= expected.max_cost);
  if (expected.max_total_tokens !== undefined) {
    check('tokens', (context.providerResponse.tokenUsage?.total || 0) <= expected.max_total_tokens);
  }
  if (expected.max_duration_ms !== undefined) check('duration', (meta.durationMs || 0) <= expected.max_duration_ms);
  if (!checks.length) check('no assertions configured', false);

  const failures = checks.filter((item) => !item.pass);
  const pendingText = pendingChecks.length ? `; pending: ${pendingChecks.map((item) => `${item.name} (${item.detail})`).join('; ')}` : '';
  return {
    pass: failures.length === 0,
    score: failures.length === 0 ? 1 : 0,
    reason:
      (failures.length === 0
        ? `${checks.length} deterministic checks passed`
        : failures.map((item) => `${item.name}${item.detail ? ` (${item.detail})` : ''}`).join('; ')) + pendingText,
    componentResults: [
      ...checks.map((item) => ({
        pass: item.pass,
        score: item.pass ? 1 : 0,
        reason: `${item.name}${item.detail ? `: ${item.detail}` : ''}`,
      })),
      ...pendingChecks.map((item) => ({ pass: true, score: 1, reason: `pending: ${item.name}: ${item.detail}` })),
    ],
  };
}
