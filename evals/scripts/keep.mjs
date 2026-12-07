#!/usr/bin/env node
/* Copy a run's record.json and summary.md from .runs/ into the committed
 * records/<date>-<revision>[-<gate>]/ directory. Traces and raw output stay in
 * .runs/: they hold workspace paths and agent output that are not reviewed. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { SCHEMA } from './record.mjs';

const EVALS_ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));

export function recordDirName(record) {
  const date = String(record.run?.timestamp || new Date().toISOString()).slice(0, 10);
  const revision = String(record.run?.revision || 'unknown').slice(0, 12);
  const gate = record.run?.gate && record.run.gate !== 'local' ? `-${record.run.gate}` : '';
  return `${date}-${revision}${gate}`;
}

const invoked = process.argv[1] ? path.resolve(process.argv[1]) : '';
if (invoked === fileURLToPath(import.meta.url)) {
  const [runDirArg] = process.argv.slice(2);
  if (!runDirArg) {
    console.error('usage: npm --prefix evals run record:keep -- <.runs/run-dir>');
    process.exit(2);
  }
  const runDir = path.resolve(runDirArg);
  const recordPath = path.join(runDir, 'record.json');
  if (!fs.existsSync(recordPath)) {
    console.error(`no record.json in ${runDir}`);
    process.exit(1);
  }
  const record = JSON.parse(fs.readFileSync(recordPath, 'utf8'));
  if (record.schema !== SCHEMA) {
    console.error(`record schema ${record.schema} is not ${SCHEMA}; rerun scripts/record.mjs on the run directory`);
    process.exit(1);
  }
  if (record.run?.dirty) console.warn('warning: the run used uncommitted changes; the revision does not reproduce it');
  const target = path.join(EVALS_ROOT, 'records', recordDirName(record));
  if (fs.existsSync(target)) {
    console.error(`${path.relative(EVALS_ROOT, target)} already exists; keep one record per directory`);
    process.exit(1);
  }
  fs.mkdirSync(target, { recursive: true });
  fs.copyFileSync(recordPath, path.join(target, 'record.json'));
  if (fs.existsSync(path.join(runDir, 'summary.md'))) fs.copyFileSync(path.join(runDir, 'summary.md'), path.join(target, 'summary.md'));
  console.log(path.relative(process.cwd(), target));
}
