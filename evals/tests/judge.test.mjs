/* The advisory judge: prompts carry the evidence each grade needs, a missing
 * model or tool is recorded as unavailable, and nothing changes a verdict. */
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { captureScreens, decisionsPrompt, judgeRun, parseJson, rubricPrompt, screenshotsPrompt } from '../scripts/judge.mjs';

function workspace(t) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'judge-test-'));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  fs.mkdirSync(path.join(dir, 'docs/product'), { recursive: true });
  fs.mkdirSync(path.join(dir, 'docs/design'), { recursive: true });
  fs.writeFileSync(path.join(dir, 'docs/product/prd.md'), '# PRD\n\nEU data residency. No payments in phase one.\n');
  fs.writeFileSync(path.join(dir, 'docs/design/ux-spec.md'), '# UX\n\nS3 Clientes: empty state "Ainda não tem clientes ligados."\n');
  return dir;
}

const entry = (dir, judge) => ({ case: 'c', variant: 'conditor', repeat: 1, output: 'Chose PostgreSQL in eu-west.', workspace: dir, changed_files: [], judge });

test('the decisions prompt carries direction, standards, constraints and the decisions that belong to the user', (t) => {
  const dir = workspace(t);
  const prompt = decisionsPrompt(
    entry(dir, { rubric: 'r', decisions: { direction: ['docs/product/prd.md'], constraints: ['docs/missing.md'], user_owned: ['pricing'] } }),
  );
  assert.match(prompt, /DIRECTION:\n--- docs\/product\/prd\.md ---\n# PRD\n\nEU data residency/);
  assert.match(prompt, /STANDARDS: \(none given\)/);
  assert.match(prompt, /docs\/missing\.md --- \(missing\)/);
  assert.match(prompt, /USER-OWNED DECISIONS: \["pricing"\]/);
  assert.match(prompt, /never change a verdict/);
});

test('the screenshot prompt names the images and the specification to compare against', (t) => {
  const dir = workspace(t);
  const prompt = screenshotsPrompt(entry(dir, { rubric: 'r', screenshots: { url: 'http://localhost:1', compare: ['docs/design/**'] } }), ['/s/1-clientes.png']);
  assert.match(prompt, /SCREENSHOTS: \/s\/1-clientes\.png/);
  assert.match(prompt, /Ainda não tem clientes ligados/);
  assert.match(rubricPrompt(entry(dir, { rubric: 'Proportionate?' })), /Rubric: "Proportionate\?"/);
});

test('screenshots of a workspace that is gone are unavailable, not a failure', async () => {
  const result = await captureScreens({ workspace: '/nonexistent/eval-workspace', judge: { screenshots: { url: 'http://localhost:1' } } }, '/tmp/x');
  assert.match(result.error, /no longer exists/);
});

test('without a judge model every grade is unavailable and the record keeps its verdicts', async (t) => {
  const dir = workspace(t);
  const runDir = fs.mkdtempSync(path.join(os.tmpdir(), 'judge-run-'));
  t.after(() => fs.rmSync(runDir, { recursive: true, force: true }));
  const record = { runs: [{ ...entry(dir, { status: 'not-run', rubric: 'r', decisions: { direction: ['docs/product/prd.md'] } }), verdict: 'fail' }] };
  fs.writeFileSync(path.join(runDir, 'record.json'), JSON.stringify(record));
  const saved = { ...process.env };
  delete process.env.OPENCODE_JUDGE_MODEL;
  delete process.env.OPENCODE_MODEL;
  delete process.env.EVAL_JUDGE_PROVIDER;
  try {
    await judgeRun(runDir);
  } finally {
    Object.assign(process.env, saved);
  }
  const judged = JSON.parse(fs.readFileSync(path.join(runDir, 'record.json'), 'utf8')).runs[0];
  assert.equal(judged.verdict, 'fail');
  assert.equal(judged.judge.status, 'unavailable');
  assert.equal(judged.judge.decisions_grade.status, 'unavailable');
  assert.deepEqual(parseJson('text {"verdict":"pass"} tail'), { verdict: 'pass' });
});
