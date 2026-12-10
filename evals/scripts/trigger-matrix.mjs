#!/usr/bin/env node
/* Trigger matrix lint and promptfoo test source. It never calls a model. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';

const EVALS_ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const REPO_ROOT = path.resolve(EVALS_ROOT, '..');
const MATRIX_PATH = path.join(EVALS_ROOT, 'triggers', 'matrix.yaml');

export const PHASES = [
  'planning',
  'requirements',
  'design',
  'implementation',
  'testing',
  'deployment',
  'maintenance',
  'cross-phase',
];
// Strategy cycle phases are valid for strategy prompts; coverage is checked for the lifecycle phases only.
export const STRATEGY_PHASES = ['understand', 'choose', 'commit', 'review'];
const PHASE_SET = new Set([...PHASES, ...STRATEGY_PHASES]);
const ID_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

function frontmatter(text) {
  const match = String(text).match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return {};
  try {
    return yaml.load(match[1]) || {};
  } catch {
    return {};
  }
}

function list(value) {
  if (value == null) return [];
  return []
    .concat(value)
    .flatMap((item) => String(item).split(','))
    .map((item) => item.trim())
    .filter(Boolean);
}

const MIN_DISTRACTORS = 3;

export function inventoryBundles(matrix) {
  return list(matrix?.inventory?.bundles);
}

export function loadSkills() {
  const skills = new Map();
  const plugins = path.join(REPO_ROOT, 'plugins');
  for (const bundle of fs.readdirSync(plugins).sort()) {
    const skillsDir = path.join(plugins, bundle, 'skills');
    if (!fs.existsSync(skillsDir)) continue;
    for (const name of fs.readdirSync(skillsDir).sort()) {
      const file = path.join(skillsDir, name, 'SKILL.md');
      if (!fs.existsSync(file)) continue;
      const data = frontmatter(fs.readFileSync(file, 'utf8'));
      const meta = data.metadata || {};
      if (skills.has(name)) continue;
      skills.set(name, {
        id: name,
        bundle,
        kind: meta.kind,
        phase: meta.phase,
        explicitOnly: data['disable-model-invocation'] === true,
        file: path.relative(REPO_ROOT, file),
      });
    }
  }
  return skills;
}

export function loadMatrix(file = MATRIX_PATH) {
  let data;
  try {
    data = yaml.load(fs.readFileSync(file, 'utf8'));
  } catch (error) {
    throw new Error(`${path.relative(REPO_ROOT, file)}: invalid YAML: ${error.message}`);
  }
  if (!data || typeof data !== 'object') {
    throw new Error(`${path.relative(REPO_ROOT, file)}: matrix must be a YAML object`);
  }
  return data;
}

export function validateMatrix(matrix, skills = loadSkills()) {
  const errors = [];
  const warnings = [];
  const entries = Array.isArray(matrix) ? matrix : matrix?.prompts;
  if (!Array.isArray(entries)) {
    return { errors: ['matrix must define a prompts array'], warnings, entries: [], stats: null };
  }

  if (entries.length < 20 || entries.length > 40) {
    errors.push(`matrix has ${entries.length} prompts; expected about 30 (20-40)`);
  }
  if (matrix?.version !== undefined && matrix.version !== 1) {
    errors.push(`matrix version must be 1, got ${JSON.stringify(matrix.version)}`);
  }

  const ids = new Set();
  const phaseCounts = Object.fromEntries([...PHASES, ...STRATEGY_PHASES].map((phase) => [phase, 0]));
  const activityCounts = new Map();

  entries.forEach((entry, index) => {
    const where = `prompts[${index}]${entry?.id ? ` (${entry.id})` : ''}`;
    if (!entry || typeof entry !== 'object' || Array.isArray(entry)) {
      errors.push(`${where}: entry must be an object`);
      return;
    }

    if (typeof entry.id !== 'string' || !ID_RE.test(entry.id)) {
      errors.push(`${where}: id must be lowercase kebab-case`);
    } else if (ids.has(entry.id)) {
      errors.push(`${where}: duplicate id ${entry.id}`);
    } else {
      ids.add(entry.id);
    }

    if (!PHASE_SET.has(entry.phase)) {
      errors.push(`${where}: phase ${JSON.stringify(entry.phase)} is not one of ${[...PHASES, ...STRATEGY_PHASES].join(', ')}`);
    } else {
      phaseCounts[entry.phase] += 1;
    }

    if (typeof entry.prompt !== 'string' || !entry.prompt.trim()) {
      errors.push(`${where}: prompt is required`);
    } else if (entry.prompt.trim().length < 40) {
      warnings.push(`${where}: prompt is short; confirm it reads like a real request`);
    }

    const expect = entry.expect;
    if (!expect || typeof expect !== 'object' || Array.isArray(expect)) {
      errors.push(`${where}: expect object is required`);
    }

    const activity = String(expect?.activity || '').trim();
    if (!activity) {
      errors.push(`${where}: expect.activity is required`);
    } else {
      const skill = skills.get(activity);
      if (!skill) {
        errors.push(`${where}: unknown activity skill ${activity}`);
      } else {
        if (!skill.kind) {
          errors.push(`${where}: ${activity} has no kind; cannot confirm it is an activity`);
        } else if (skill.kind !== 'activity') {
          errors.push(`${where}: ${activity} is kind ${skill.kind}, not an activity`);
        }
        if (
          PHASE_SET.has(entry.phase) &&
          skill.phase &&
          skill.phase !== 'cross-phase' &&
          entry.phase !== 'cross-phase' &&
          skill.phase !== entry.phase
        ) {
          errors.push(`${where}: phase ${entry.phase} does not match ${activity} phase ${skill.phase}`);
        }
      }
      activityCounts.set(activity, (activityCounts.get(activity) || 0) + 1);
    }

    const expertise = list(expect?.expertise);
    const seenExpertise = new Set();
    for (const name of expertise) {
      if (seenExpertise.has(name)) errors.push(`${where}: duplicate expertise ${name}`);
      seenExpertise.add(name);
      const skill = skills.get(name);
      if (!skill) errors.push(`${where}: unknown expertise skill ${name}`);
      else if (skill.kind && !['method', 'workflow', 'system'].includes(skill.kind)) {
        errors.push(`${where}: ${name} is kind ${skill.kind}, not supporting expertise`);
      }
    }

    const propose = list(expect?.propose);
    const seenPropose = new Set();
    for (const name of propose) {
      if (seenPropose.has(name)) errors.push(`${where}: duplicate propose ${name}`);
      seenPropose.add(name);
      const skill = skills.get(name);
      if (!skill) errors.push(`${where}: unknown propose skill ${name}`);
      else {
        if (!skill.explicitOnly) errors.push(`${where}: propose ${name} is not marked explicit-only`);
        if (skill.kind && skill.kind !== 'activity') errors.push(`${where}: propose ${name} is kind ${skill.kind}, not an activity`);
      }
      if (name === activity) errors.push(`${where}: propose includes the expected activity ${name}`);
    }

    const anti = list(entry.anti);
    if (!anti.length) errors.push(`${where}: anti must list at least one skill`);
    const seenAnti = new Set();
    for (const name of anti) {
      if (seenAnti.has(name)) errors.push(`${where}: duplicate anti ${name}`);
      seenAnti.add(name);
      if (!skills.has(name)) errors.push(`${where}: unknown anti skill ${name}`);
      if (name === activity) errors.push(`${where}: anti includes the expected activity ${name}`);
      if (expertise.includes(name)) errors.push(`${where}: anti includes expected expertise ${name}`);
    }
  });

  for (const phase of PHASES) {
    if (!phaseCounts[phase]) errors.push(`matrix does not cover phase ${phase}`);
  }

  // One fixed inventory for every prompt. It must contain every bundle the
  // matrix refers to, or an expected skill is absent and an anti skill passes
  // vacuously; and it must contain distractor domains that no prompt expects.
  const inventory = inventoryBundles(matrix);
  const known = new Set([...skills.values()].map((skill) => skill.bundle));
  if (!inventory.length) errors.push('inventory.bundles is required: one fixed set installed for every prompt');
  const seenBundles = new Set();
  for (const bundle of inventory) {
    if (seenBundles.has(bundle)) errors.push(`inventory: duplicate bundle ${bundle}`);
    seenBundles.add(bundle);
    if (!known.has(bundle)) errors.push(`inventory: unknown bundle ${bundle}`);
  }
  const expected = new Set();
  const referenced = new Set();
  for (const entry of entries) {
    for (const name of [entry?.expect?.activity, ...list(entry?.expect?.expertise), ...list(entry?.expect?.propose)]) {
      const bundle = skills.get(name)?.bundle;
      if (bundle) expected.add(bundle);
    }
    for (const name of [entry?.expect?.activity, ...list(entry?.expect?.expertise), ...list(entry?.expect?.propose), ...list(entry?.anti)]) {
      const bundle = skills.get(name)?.bundle;
      if (bundle) referenced.add(bundle);
    }
  }
  for (const bundle of [...referenced].sort()) {
    if (!seenBundles.has(bundle)) errors.push(`inventory: missing bundle ${bundle}, which the matrix refers to`);
  }
  const distractors = inventory.filter((bundle) => !expected.has(bundle));
  if (inventory.length && distractors.length < MIN_DISTRACTORS) {
    errors.push(`inventory needs at least ${MIN_DISTRACTORS} distractor bundles that no prompt expects, got ${distractors.length}`);
  }

  return {
    errors,
    warnings,
    entries,
    stats: { count: entries.length, phaseCounts, activityCounts, inventory, distractors },
  };
}

export function toPromptfooTests(matrix) {
  const entries = Array.isArray(matrix) ? matrix : matrix?.prompts || [];
  // The same inventory for every prompt: what is installed must not depend on
  // the expected answer.
  const bundles = inventoryBundles(matrix).join(',');
  return entries.map((entry) => {
    const expertise = list(entry.expect?.expertise);
    const propose = list(entry.expect?.propose);
    const anti = list(entry.anti);
    return {
      description: entry.id,
      vars: {
        id: entry.id,
        prompt: entry.prompt,
        phase: entry.phase,
        expectActivity: entry.expect?.activity || '',
        expectExpertise: expertise.join(','),
        expectPropose: propose.join(','),
        anti: anti.join(','),
        bundles,
        timeout_sec: 240,
      },
      metadata: { gate: 'manual', stage: entry.phase, kind: 'trigger' },
      assert: [{ type: 'javascript', value: 'file://assertions/trigger.mjs' }],
    };
  });
}

function printTable(matrix) {
  const rows = (Array.isArray(matrix) ? matrix : matrix?.prompts || []).map((entry) => ({
    id: entry.id,
    phase: entry.phase,
    activity: entry.expect?.activity || '',
    expertise: list(entry.expect?.expertise).join(', ') || '-',
    anti: list(entry.anti).join(', '),
  }));
  const columns = ['id', 'phase', 'activity', 'expertise', 'anti'];
  const widths = Object.fromEntries(
    columns.map((column) => [column, Math.max(column.length, ...rows.map((row) => String(row[column]).length))]),
  );
  const line = (row) => columns.map((column) => String(row[column]).padEnd(widths[column])).join('  ');
  console.log(line(Object.fromEntries(columns.map((column) => [column, column]))));
  console.log(columns.map((column) => '-'.repeat(widths[column])).join('  '));
  for (const row of rows) console.log(line(row));
}

const usage = `usage: node scripts/trigger-matrix.mjs [--list]

Validate evals/triggers/matrix.yaml without calling a model.
  --list   print the matrix as a table after validation
  -h, --help  show this help`;

const invoked = process.argv[1] ? path.resolve(process.argv[1]) : '';
if (invoked === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  if (args.includes('-h') || args.includes('--help')) {
    console.log(usage);
    process.exit(0);
  }
  const unknown = args.filter((arg) => arg !== '--list');
  if (unknown.length) {
    console.error(`unknown argument ${unknown[0]}\n\n${usage}`);
    process.exit(2);
  }

  let matrix;
  try {
    matrix = loadMatrix();
  } catch (error) {
    console.error(error.message);
    process.exit(1);
  }

  const { errors, warnings, stats } = validateMatrix(matrix);
  if (errors.length) {
    console.error(`trigger matrix lint failed (${errors.length}):`);
    for (const error of errors) console.error(`  - ${error}`);
    process.exit(1);
  }
  for (const warning of warnings) console.warn(`warning: ${warning}`);

  if (args.includes('--list')) {
    printTable(matrix);
  } else {
    const shown = [...PHASES, ...STRATEGY_PHASES.filter((phase) => stats.phaseCounts[phase])];
    const phases = shown.map((phase) => `${phase} ${stats.phaseCounts[phase]}`).join(', ');
    console.log(`trigger matrix ok: ${stats.count} prompts; ${phases}`);
    console.log(`inventory: ${stats.inventory.length} bundles, ${stats.distractors.length} with no expected skill`);
  }
}

export default function triggerTests() {
  const matrix = loadMatrix();
  const skills = loadSkills();
  const { errors } = validateMatrix(matrix, skills);
  if (errors.length) {
    throw new Error(`trigger matrix invalid:\n${errors.map((error) => `  - ${error}`).join('\n')}`);
  }
  return toPromptfooTests(matrix);
}
