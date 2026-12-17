import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const usage = `usage: node scripts/run.mjs <case|pr|ci|nightly|full> [case-id] [--provider opencode|claude-code] [--repeats N] [--variant conditor|baseline|both] [--yes]

  --provider P  client that runs the cases: opencode (default, EVAL_PROVIDER) or claude-code
  --repeats N   runs per case and variant (default EVAL_REPEATS, else 1 for case, pr and ci and 3 for nightly and full)
  --variant V   conditor (default), baseline (no Conditor skills) or both
  --yes         required with EVAL_FULL=1 for the full suite`;

const mode = process.argv[2];
const rest = process.argv.slice(3);
const gates = { case: null, pr: 'pr', ci: 'pr', nightly: 'nightly', full: null };
if (!(mode in gates)) {
  console.error(usage);
  process.exit(2);
}

function option(name) {
  const index = rest.indexOf(name);
  if (index === -1) return undefined;
  const value = rest[index + 1];
  if (!value || value.startsWith('--')) {
    console.error(`${name} needs a value\n\n${usage}`);
    process.exit(2);
  }
  rest.splice(index, 2);
  return value;
}

// Gates that block a pull request run each case once; nightly and full runs repeat.
const defaultRepeats = ['nightly', 'full'].includes(mode) ? 3 : 1;
const repeats = Number(option('--repeats') ?? process.env.EVAL_REPEATS ?? defaultRepeats);
if (!Number.isInteger(repeats) || repeats < 1) {
  console.error(`--repeats must be a positive integer, got ${repeats}`);
  process.exit(2);
}
const provider = option('--provider') ?? process.env.EVAL_PROVIDER ?? 'opencode';
if (!['opencode', 'claude-code'].includes(provider)) {
  console.error(`--provider must be opencode or claude-code, got ${provider}`);
  process.exit(2);
}
const variantArg = option('--variant') ?? process.env.EVAL_VARIANTS ?? 'conditor';
const variants = variantArg === 'both' ? ['conditor', 'baseline'] : [variantArg];
if (!variants.every((variant) => ['conditor', 'baseline'].includes(variant))) {
  console.error(`--variant must be conditor, baseline or both, got ${variantArg}`);
  process.exit(2);
}

// Nightly and full runs are long and unattended: cap each turn and each case unless
// the caller chose a cap. A value of 0 turns a cap off.
const budgets = ['nightly', 'full'].includes(mode) ? { EVAL_MAX_BUDGET_USD: '5', EVAL_MAX_CASE_USD: '20' } : {};
for (const [name, value] of Object.entries(budgets)) process.env[name] ??= value;
if (process.env.EVAL_MAX_BUDGET_USD === '0') delete process.env.EVAL_MAX_BUDGET_USD;

const filter = [];
if (mode === 'case') {
  const id = rest.find((arg) => !arg.startsWith('--'));
  if (!id) {
    console.error('usage: npm run eval:case -- <case-id> [--provider opencode|claude-code] [--repeats N] [--variant conditor|baseline|both]');
    process.exit(2);
  }
  filter.push('--filter-pattern', `^${id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}$`);
} else if (gates[mode]) {
  filter.push('--filter-metadata', `gate=${gates[mode]}`);
} else if (mode === 'full' && (process.env.EVAL_FULL !== '1' || !rest.includes('--yes'))) {
  console.error('Refusing to run the full suite. Use EVAL_FULL=1 npm run eval:full -- --yes');
  process.exit(2);
}

const stamp = new Date().toISOString().replace(/[:.]/g, '-');
const runDir = path.resolve('.runs', `${stamp}-${mode}`);
const rawDir = path.join(runDir, 'raw');
fs.mkdirSync(rawDir, { recursive: true });
console.log(`run ${runDir}: ${provider}; variants ${variants.join(', ')}; ${repeats} repeat(s)`);

// Each variant and repeat is a separate promptfoo run with its own raw output
// and trace directory, so the record keeps every run rather than an aggregate.
let status = 0;
for (const variant of variants) {
  for (let repeat = 1; repeat <= repeats; repeat += 1) {
    const label = `${variant}-r${repeat}`;
    const rawPath = path.join(rawDir, `${label}.json`);
    const args = [
      'promptfoo',
      'eval',
      '-c',
      'promptfooconfig.yaml',
      '--no-cache',
      '--no-write',
      '--no-share',
      '--no-progress-bar',
      '--no-table',
      '--max-concurrency',
      String(process.env.EVAL_CONCURRENCY || 2),
      '--output',
      rawPath,
      '--filter-providers',
      `^${provider}$`,
      ...filter,
    ];
    const env = {
      ...process.env,
      EVAL_GATE: mode,
      EVAL_PROVIDER: provider,
      EVAL_VARIANT: variant,
      EVAL_REPEAT: String(repeat),
      EVAL_TRACE_DIR: path.join(runDir, 'traces', variant, `r${repeat}`),
      EVAL_ROOT: process.cwd(),
    };
    console.log(`--- ${label}`);
    const proc = spawnSync('npx', args, { stdio: 'inherit', env });
    // The baseline is a comparison, not a gate: only Conditor runs set the exit.
    if (variant === 'conditor' && proc.status !== 0) status = Math.max(status, proc.status ?? 2);
  }
}

const env = { ...process.env, EVAL_GATE: mode, EVAL_PROVIDER: provider, EVAL_REPEATS: String(repeats) };
if (fs.readdirSync(rawDir).some((name) => name.endsWith('.json'))) {
  const rec = spawnSync('node', ['scripts/record.mjs', runDir], { stdio: 'inherit', env });
  if (rec.status !== 0) process.exit(rec.status || 2);
  if (process.env.EVAL_JUDGE === '1') {
    // Advisory only: the judge never changes this exit code.
    spawnSync('node', ['scripts/judge.mjs', runDir], { stdio: 'inherit', env });
  }
} else if (!status) {
  status = 2;
}

process.exit(status);
