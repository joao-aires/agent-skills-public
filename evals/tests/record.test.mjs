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
  assert.equal(record.schema, 2);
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
