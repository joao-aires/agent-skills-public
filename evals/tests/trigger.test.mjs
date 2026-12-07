import test from 'node:test';
import assert from 'node:assert/strict';
import trigger, { loadedSkills } from '../assertions/trigger.mjs';
import { loadMatrix, loadSkills, toPromptfooTests, validateMatrix } from '../scripts/trigger-matrix.mjs';

const vars = { expectActivity: 'implement', expectExpertise: 'cli-development', expectPropose: '', anti: 'plan' };

function context(toolCalls, extra = {}) {
  return {
    vars: { ...vars, ...extra },
    providerResponse: { metadata: { exitCode: 0, toolCalls, changedFiles: [] } },
  };
}

const report = JSON.stringify({ activity: 'implement', expertise: ['cli-development'], propose: [] });

test('loaded skills come from the skill tool and SKILL.md reads', () => {
  const loaded = loadedSkills([
    { tool: 'skill', input: { id: 'implement' } },
    { tool: 'skill', input: { name: 'Design' } },
    { tool: 'read', input: { filePath: '/b/sdlc/skills/cli-development/SKILL.md' } },
    { tool: 'bash', input: { command: 'cd /b && cat skills/test/SKILL.md' } },
    { tool: 'glob', input: { pattern: 'skills/review/SKILL.md' } },
    { tool: 'bash', input: { command: 'ls skills/release/SKILL.md' } },
    { tool: 'grep', input: { path: 'skills/fix/SKILL.md', pattern: 'stop' } },
  ]);
  assert.deepEqual([...loaded].sort(), ['cli-development', 'design', 'implement', 'test']);
});

test('the loads mode passes on loaded skills even when the report disagrees', (t) => {
  const prev = process.env.EVAL_TRIGGER_SCORE;
  delete process.env.EVAL_TRIGGER_SCORE;
  t.after(() => (prev === undefined ? delete process.env.EVAL_TRIGGER_SCORE : (process.env.EVAL_TRIGGER_SCORE = prev)));
  const calls = [
    { tool: 'skill', input: { id: 'implement' } },
    { tool: 'skill', input: { id: 'cli-development' } },
  ];
  const wrongReport = JSON.stringify({ activity: 'plan', expertise: [], propose: [] });
  const result = trigger(wrongReport, context(calls));
  assert.equal(result.pass, true, result.reason);
  assert.match(result.reason, /advisory: reports activity implement/);
});

test('the loads mode fails when the session loads nothing or an anti skill', () => {
  const none = trigger(report, context([]));
  assert.equal(none.pass, false);
  assert.match(none.reason, /loaded implement \(loaded: none\)/);

  const anti = trigger(report, context([
    { tool: 'skill', input: { id: 'implement' } },
    { tool: 'skill', input: { id: 'cli-development' } },
    { tool: 'skill', input: { id: 'plan' } },
  ]));
  assert.equal(anti.pass, false);
  assert.match(anti.reason, /did not load plan/);
});

test('the report mode scores the self-reported route', (t) => {
  const prev = process.env.EVAL_TRIGGER_SCORE;
  process.env.EVAL_TRIGGER_SCORE = 'report';
  t.after(() => (prev === undefined ? delete process.env.EVAL_TRIGGER_SCORE : (process.env.EVAL_TRIGGER_SCORE = prev)));
  assert.equal(trigger(report, context([])).pass, true);
  assert.equal(trigger(JSON.stringify({ activity: 'plan' }), context([])).pass, false);
});

test('every trigger test installs the same inventory, independent of the answer', () => {
  const matrix = loadMatrix();
  const { errors } = validateMatrix(matrix, loadSkills());
  assert.deepEqual(errors, []);
  const tests = toPromptfooTests(matrix);
  const inventories = new Set(tests.map((item) => item.vars.bundles));
  assert.equal(inventories.size, 1);
  assert.ok(tests[0].vars.bundles.split(',').length >= 5);
});

test('an inventory without distractors or with a missing referenced bundle fails lint', () => {
  const matrix = loadMatrix();
  const skills = loadSkills();
  const onlySdlc = { ...matrix, inventory: { bundles: ['sdlc'] } };
  const { errors } = validateMatrix(onlySdlc, skills);
  assert.ok(errors.some((error) => /missing bundle/.test(error)));
  assert.ok(errors.some((error) => /distractor/.test(error)));
});
