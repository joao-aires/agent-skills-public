#!/usr/bin/env node
/* Print the bundles a run needs, one per line, so a workflow can build exactly
 * the packages its cases install. It never calls a model. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';

const EVALS_ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const DEFAULT_BUNDLE = 'sdlc';

export function splitBundles(value) {
  const names = Array.isArray(value) ? value.flatMap((item) => String(item).split(',')) : String(value || DEFAULT_BUNDLE).split(',');
  return names.map((name) => String(name).trim()).filter(Boolean);
}

// Every plugin in the repository, for a case that installs the whole collection.
export function allBundles() {
  const root = path.join(EVALS_ROOT, '..', 'plugins');
  return fs
    .readdirSync(root, { withFileTypes: true })
    .filter((entry) => entry.isDirectory() && fs.existsSync(path.join(root, entry.name, 'skills')))
    .map((entry) => entry.name)
    .sort();
}

// `all` expands to every plugin. A case whose `bundles` var is a list runs once
// per entry (promptfoo expands array vars), so a list is an install-size grid.
export function resolveBundles(value) {
  const names = splitBundles(value);
  return [...new Set(names.flatMap((name) => (name === 'all' ? allBundles() : [name])))];
}

export function caseBundles(gate) {
  const found = new Set();
  const dir = path.join(EVALS_ROOT, 'cases');
  for (const name of fs.readdirSync(dir).filter((entry) => entry.endsWith('.yaml'))) {
    const data = yaml.load(fs.readFileSync(path.join(dir, name), 'utf8'));
    if (gate && data?.metadata?.gate !== gate) continue;
    for (const bundle of resolveBundles(data?.vars?.bundles)) found.add(bundle);
  }
  return found;
}

export function triggerBundles() {
  const matrix = yaml.load(fs.readFileSync(path.join(EVALS_ROOT, 'triggers', 'matrix.yaml'), 'utf8'));
  return new Set(resolveBundles(matrix?.inventory?.bundles || []));
}

const usage = `usage: node scripts/bundles.mjs [--gate <pr|nightly>] [--triggers]

Print the bundles that the selected cases install, one per line.
  --gate <gate>  only cases with this metadata.gate (default: every case)
  --triggers     add the trigger matrix's fixed inventory`;

const invoked = process.argv[1] ? path.resolve(process.argv[1]) : '';
if (invoked === fileURLToPath(import.meta.url)) {
  const args = process.argv.slice(2);
  if (args.includes('-h') || args.includes('--help')) {
    console.log(usage);
    process.exit(0);
  }
  const gateIndex = args.indexOf('--gate');
  const gate = gateIndex === -1 ? null : args[gateIndex + 1];
  if (gateIndex !== -1 && !gate) {
    console.error(usage);
    process.exit(2);
  }
  const bundles = caseBundles(gate);
  if (args.includes('--triggers')) for (const bundle of triggerBundles()) bundles.add(bundle);
  console.log([...bundles].sort().join('\n'));
}
