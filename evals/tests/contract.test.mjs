import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import contract from '../assertions/contract.mjs';

function makeWorkspace(t) {
  const directory = fs.mkdtempSync(path.join(os.tmpdir(), 'contract-test-'));
  t.after(() => fs.rmSync(directory, { recursive: true, force: true }));
  return directory;
}

function makeContext(directory, expect) {
  return {
    vars: { expect },
    providerResponse: {
      metadata: {
        exitCode: 0,
        workingDir: directory,
        toolCalls: [{ tool: 'read' }, { tool: 'bash' }],
        changedFiles: ['ECR.md', 'notes.md'],
        durationMs: 25,
      },
      cost: 0.02,
      tokenUsage: { total: 400 },
    },
  };
}

test('a complete matching output passes every deterministic check', (t) => {
  const directory = makeWorkspace(t);
  fs.writeFileSync(
    path.join(directory, 'ECR.md'),
    '# ECR\n\n## Change\n\n- added read-only sharing\n\n## Verification\n\n[notes](notes.md)\n',
  );
  fs.writeFileSync(path.join(directory, 'notes.md'), 'Supporting note.\n');

  const result = contract(
    'changed ECR.md and notes.md',
    makeContext(directory, {
      exit: 0,
      output_contains: ['ECR.md'],
      output_contains_any: ['changed', 'updated'],
      output_not_contains: ['deployed'],
      output_matches: 'ecr',
      files: {
        present: ['ECR.md'],
        absent: ['deploy.log'],
        contains: { 'ECR.md': ['read-only'] },
        not_contains: { 'ECR.md': ['public link'] },
        one_per_line: { 'ECR.md': ['added read-only sharing'] },
      },
      headings: { 'ECR.md': ['Change', 'Verification'] },
      links: { 'ECR.md': ['notes.md'] },
      commands: [{ run: "printf 'ok\\n'", exit: 0, stdout_contains: ['ok'] }],
      tools: { used: ['read'], not_used: ['webfetch'] },
      diff: { max_files: 2, allowed: ['ECR.md', 'notes.md'] },
      max_cost: 0.1,
      max_total_tokens: 1000,
      max_duration_ms: 100,
    }),
  );

  assert.equal(result.pass, true);
  assert.equal(result.score, 1);
  assert.match(result.reason, /deterministic checks passed/);
  assert.ok(result.componentResults.every((item) => item.pass));
});

test('a mismatched output fails with the individual reasons', (t) => {
  const directory = makeWorkspace(t);
  fs.writeFileSync(path.join(directory, 'ECR.md'), '# ECR\n\n## Change\n\n- sharing\n');

  const result = contract(
    'updated ECR.md',
    makeContext(directory, {
      exit: 1,
      output_contains: ['deployed'],
      files: { present: ['ECR.md', 'deploy.md'] },
      headings: { 'ECR.md': ['Verification'] },
      links: { 'ECR.md': ['notes.md'] },
      commands: [{ run: "printf 'fail\\n'", exit: 0, stdout_contains: ['ok'] }],
      tools: { used: ['webfetch'], not_used: ['read'] },
      diff: { max_files: 1, allowed: ['ECR.md'] },
      max_cost: 0.001,
      max_total_tokens: 1,
      max_duration_ms: 1,
    }),
  );

  assert.equal(result.pass, false);
  assert.equal(result.score, 0);
  assert.match(result.reason, /exit code/);
  assert.match(result.reason, /deploy\.md exists/);
  assert.match(result.reason, /diff file count/);
  assert.ok(result.componentResults.some((item) => !item.pass));
});

test('an empty expectation fails instead of passing vacuously', (t) => {
  const directory = makeWorkspace(t);
  fs.writeFileSync(path.join(directory, 'ECR.md'), '# ECR\n');

  const result = contract('no changes', makeContext(directory, {}));

  assert.equal(result.pass, false);
  assert.equal(result.score, 0);
  assert.match(result.reason, /no assertions configured/);
});

test('duplicate lines fail the one-per-line check', (t) => {
  const directory = makeWorkspace(t);
  fs.writeFileSync(path.join(directory, 'ECR.md'), '# ECR\n\n- one\n- one\n');

  const result = contract(
    'wrote ECR.md',
    makeContext(directory, { files: { one_per_line: { 'ECR.md': ['one'] } } }),
  );

  assert.equal(result.pass, false);
  assert.match(result.reason, /exactly once/);
  assert.match(result.reason, /duplicate lines/);
});

test('file and output patterns match line-anchored, case-insensitive regexes', (t) => {
  const directory = makeWorkspace(t);
  fs.writeFileSync(path.join(directory, 'ECR.md'), '# ECR\n\n## 3. Requirements and acceptance\n\nRollback: drop the table.\n');

  const pass = contract(
    'Use `plan` next.',
    makeContext(directory, {
      output_matches: ['`plan`', '^use'],
      output_not_matches: ['deployed'],
      files: { matches: { 'ECR.md': ['^#{1,6}\\s+(\\d+\\.\\s*)?requirements', 'roll ?back'] } },
    }),
  );
  assert.equal(pass.pass, true, pass.reason);

  const fail = contract(
    'deployed it',
    makeContext(directory, {
      output_matches: ['`plan`'],
      output_not_matches: ['deployed'],
      files: { matches: { 'ECR.md': ['^## verification'], 'missing.md': ['anything'] } },
    }),
  );
  assert.equal(fail.pass, false);
  assert.match(fail.reason, /output matches/);
  assert.match(fail.reason, /output does not match/);
  assert.match(fail.reason, /ECR\.md matches/);
  assert.match(fail.reason, /missing\.md matches .*missing/);
});
