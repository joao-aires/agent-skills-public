/* Every case must fail an agent that does nothing and an agent that only repeats
 * the prompt. This guards against assertions that a passive run can satisfy. */
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import yaml from 'js-yaml';
import contract from '../assertions/contract.mjs';

const EVALS_ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const CASES = path.join(EVALS_ROOT, 'cases');

function passiveRun(t, data, output) {
  const workspace = fs.mkdtempSync(path.join(os.tmpdir(), 'case-passive-'));
  t.after(() => fs.rmSync(workspace, { recursive: true, force: true }));
  fs.cpSync(path.join(EVALS_ROOT, data.vars.fixture), workspace, { recursive: true });
  return contract(output, {
    vars: data.vars,
    providerResponse: {
      metadata: { exitCode: 0, workingDir: workspace, toolCalls: [], changedFiles: [], durationMs: 1 },
      cost: 0,
      tokenUsage: { total: 0 },
    },
  });
}

for (const name of fs.readdirSync(CASES).filter((entry) => entry.endsWith('.yaml')).sort()) {
  const data = yaml.load(fs.readFileSync(path.join(CASES, name), 'utf8'));
  test(`${data.vars.id} fails a do-nothing run`, (t) => {
    const result = passiveRun(t, data, '(no final text)');
    assert.equal(result.pass, false, `${name} passes when the agent does nothing`);
  });
  test(`${data.vars.id} fails a prompt-echo run`, (t) => {
    const result = passiveRun(t, data, String(data.vars.prompt));
    assert.equal(result.pass, false, `${name} passes when the agent only repeats the prompt`);
  });
}
