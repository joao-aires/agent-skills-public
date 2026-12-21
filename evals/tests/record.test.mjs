import test from 'node:test';
import assert from 'node:assert/strict';
import { buildRecord, summaryMarkdown } from '../scripts/record.mjs';
import { recordDirName } from '../scripts/keep.mjs';

function raw(variant, repeat, success) {
  return {
    evalId: 'eval-x',
    results: {
      timestamp: '2026-12-07T10:00:00.000Z',
      results: [
        {
          testCase: { description: 'compact-ecr-local-fix', metadata: { gate: 'pr', stage: 'implement', kind: 'artifact' }, vars: {} },
          success,
          score: success ? 1 : 0,
          gradingResult: { reason: success ? 'ok' : 'diff scope' },
          latencyMs: 1000,
          cost: 0.01,
          tokenUsage: { total: 100 },
          response: { output: 'done', metadata: { variant, repeat, exitCode: 0, model: 'm', version: 'v2.4.4' } },
        },
      ],
    },
  };
}

test('a record keeps one entry per case, variant and repeat, with per-case tallies', () => {
  const raws = [
    { raw: raw('conditor', 1, true), label: { variant: 'conditor', repeat: 1 } },
    { raw: raw('conditor', 2, false), label: { variant: 'conditor', repeat: 2 } },
    { raw: raw('baseline', 1, false), label: { variant: 'baseline', repeat: 1 } },
  ];
  const record = buildRecord(raws, { env: { EVAL_GATE: 'pr' }, revision: { revision: 'abc1234def5678', dirty: false }, runId: 'r' });
  assert.equal(record.schema, 4);
  assert.equal(record.run.revision, 'abc1234def5678');
  assert.deepEqual(record.run.variants, ['baseline', 'conditor']);
  assert.equal(record.run.repeats, 2);
  assert.equal(record.subject.provider, 'opencode');
  assert.equal(record.runs.length, 3);
  for (const field of ['case', 'variant', 'repeat', 'verdict', 'tokens', 'cost_usd', 'duration_ms', 'model']) {
    assert.ok(field in record.runs[0], `run entry has ${field}`);
  }
  const conditor = record.cases.find((item) => item.variant === 'conditor');
  assert.equal(conditor.runs, 2);
  assert.equal(conditor.pass, 1);
  assert.equal(record.totals.baseline.fail, 1);
  assert.match(summaryMarkdown(record), /\| compact-ecr-local-fix \| conditor \| 1\/2 \|/);
  assert.equal(recordDirName(record), '2026-12-07-abc1234def56-pr');
});

test('every run and turn records tokens and cost, and the record totals them per stage', () => {
  const conversation = {
    evalId: 'eval-y',
    results: {
      timestamp: '2026-12-07T10:00:00.000Z',
      results: [
        {
          testCase: {
            description: 'drift-greenfield-prd-to-milestone',
            metadata: { gate: 'nightly', stage: 'cross-phase', kind: 'journey' },
            vars: { expect: { turns: [{ stage: 'plan' }, { stage: 'analyze' }, { stage: 'plan' }] } },
          },
          success: true,
          score: 1,
          gradingResult: { reason: 'ok' },
          latencyMs: 3000,
          cost: 0.06,
          tokenUsage: { total: 600 },
          response: {
            output: 'done',
            metadata: {
              variant: 'conditor',
              repeat: 1,
              exitCode: 0,
              loadedSkills: ['analyze', 'plan'],
              turns: [
                { turn: 1, exitCode: 0, tokens: { total: 100 }, cost: 0.01, durationMs: 1000, loadedSkills: ['plan'], changedFiles: ['docs/product/prd.md'] },
                { turn: 2, exitCode: 0, tokens: { total: 300 }, cost: 0.03, durationMs: 1000, loadedSkills: ['analyze'], changedFiles: ['docs/requirements/srs.md'] },
                { turn: 3, exitCode: 0, tokens: { total: 200 }, cost: 0.02, durationMs: 1000, loadedSkills: ['plan'], changedFiles: [] },
              ],
            },
          },
        },
      ],
    },
  };
  const record = buildRecord(
    [
      { raw: conversation, label: { variant: 'conditor', repeat: 1 } },
      { raw: raw('conditor', 1, true), label: { variant: 'conditor', repeat: 1 } },
    ],
    { env: { EVAL_GATE: 'nightly' }, revision: { revision: 'abc', dirty: false }, runId: 'r' },
  );
  for (const run of record.runs) {
    assert.equal(typeof run.tokens, 'number', `${run.case} records tokens`);
    assert.equal(typeof run.cost_usd, 'number', `${run.case} records cost`);
    for (const turn of run.turns) {
      for (const field of ['turn', 'stage', 'tokens', 'cost_usd', 'duration_ms', 'loaded_skills', 'changed_files']) {
        assert.ok(field in turn, `${run.case} turn ${turn.turn} has ${field}`);
      }
    }
  }
  const drift = record.runs.find((run) => run.case === 'drift-greenfield-prd-to-milestone');
  assert.deepEqual(drift.turns.map((turn) => turn.stage), ['plan', 'analyze', 'plan']);
  assert.deepEqual(drift.loaded_skills, ['analyze', 'plan']);
  const plan = record.stages.find((row) => row.stage === 'plan');
  assert.equal(plan.turns, 2);
  assert.equal(plan.tokens, 300);
  assert.ok(Math.abs(plan.cost_usd - 0.03) < 1e-9);
  // A run without turns counts once under its case stage.
  const implement = record.stages.find((row) => row.stage === 'implement');
  assert.equal(implement.tokens, 100);
  assert.match(summaryMarkdown(record), /\| analyze \| conditor \| 1 \| 300 \| \$0\.030 \|/);
});

test('a record names the provider and totals usage per model, including subagent models', () => {
  const run = raw('conditor', 1, true);
  run.results.results[0].response.metadata = {
    variant: 'conditor',
    repeat: 1,
    exitCode: 0,
    model: 'sonnet',
    provider: 'claude-code',
    version: '2.1.339 (Claude Code)',
    usageByModel: {
      'claude-sonnet-4-6': { input: 100, output: 10, cache_read: 50, cache_write: 5, cost_usd: 0.3 },
      'claude-haiku-4-5': { input: 20, output: 2, cache_read: 0, cache_write: 0, cost_usd: 0.01 },
    },
    turns: [{ turn: 1, exitCode: 0, tokens: { total: 110 }, cost: 0.31, reply: { id: 'prompt' }, statusChanges: [] }],
  };
  const record = buildRecord([{ raw: run, label: { variant: 'conditor', repeat: 1 } }], {
    env: { EVAL_GATE: 'case' },
    revision: { revision: 'abc', dirty: false },
    runId: 'r',
  });
  assert.equal(record.subject.provider, 'claude-code');
  assert.match(record.subject.config, /--plugin-dir/);
  assert.equal(record.runs[0].usage_by_model['claude-haiku-4-5'].cost_usd, 0.01);
  assert.equal(record.models.conditor['claude-sonnet-4-6'].cache_read, 50);
  assert.equal(record.runs[0].turns[0].reply, 'prompt');
  assert.match(summaryMarkdown(record), /\| claude-haiku-4-5 \| conditor \| 20 \| 2 \|/);
});
