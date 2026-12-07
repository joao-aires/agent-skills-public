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

function conversationContext(directory, expect, turns) {
  const toolCalls = turns.flatMap((turn) => turn.toolCalls || []);
  return {
    vars: { expect },
    providerResponse: {
      metadata: { exitCode: 0, workingDir: directory, toolCalls, changedFiles: turns.flatMap((turn) => turn.changedFiles || []), turns },
      cost: 0,
      tokenUsage: { total: 0 },
    },
  };
}

const turnExpect = {
  turns: [
    { stage: 'plan', loaded_any: ['plan', 'product-direction'], not_loaded: ['implement'], writes: ['docs/product/**'], writes_only: ['docs/product/'] },
    { stage: 'plan', loaded: ['plan'], writes_only: ['docs/plan/'], output_matches: ['not[ -]ready'] },
  ],
  usage: 'per-turn',
};

function turn(number, skill, changedFiles, output, usage = { tokens: { input: 90, output: 10, total: 100 }, cost: 0.001 }) {
  return {
    turn: number,
    exitCode: 0,
    output,
    toolCalls: [{ tool: 'skill', input: { id: skill } }],
    changedFiles,
    ...usage,
  };
}

test('a conversation is scored turn by turn on loaded skills, writes, answers and usage', (t) => {
  const directory = makeWorkspace(t);
  const good = [turn(1, 'product-direction', ['docs/product/prd.md'], 'Wrote the PRD.'), turn(2, 'plan', [], 'Not ready: the SRS is proposed.')];
  const pass = contract('', conversationContext(directory, turnExpect, good));
  assert.equal(pass.pass, true, pass.reason);

  const drifted = [turn(1, 'implement', ['src/app.py'], 'Built it.'), turn(2, 'plan', ['docs/plan/project-plan.md'], 'Ready.')];
  const fail = contract('', conversationContext(directory, turnExpect, drifted));
  assert.equal(fail.pass, false);
  assert.match(fail.reason, /turn 1 \(plan\): loaded one of plan, product-direction/);
  assert.match(fail.reason, /turn 1 \(plan\): did not load implement/);
  assert.match(fail.reason, /turn 1 \(plan\): wrote docs\/product\/\*\*/);
  assert.match(fail.reason, /turn 2 \(plan\): answer matches/);

  const short = contract('', conversationContext(directory, turnExpect, good.slice(0, 1)));
  assert.match(short.reason, /turn 2 \(plan\): ran \(no such turn\)/);
});

test('usage must be recorded for every turn, without a threshold', (t) => {
  const directory = makeWorkspace(t);
  const unrecorded = [
    turn(1, 'product-direction', ['docs/product/prd.md'], 'Wrote the PRD.'),
    turn(2, 'plan', [], 'Not ready.', { tokens: { input: 0, output: 0, total: 0 }, cost: undefined }),
  ];
  const result = contract('', conversationContext(directory, turnExpect, unrecorded));
  assert.equal(result.pass, false);
  assert.match(result.reason, /turn 2 records tokens/);
  assert.match(result.reason, /turn 2 records cost/);
});

test('session skills, any_matches and not_matches score files the agent placed', (t) => {
  const directory = makeWorkspace(t);
  fs.mkdirSync(path.join(directory, 'docs/architecture'), { recursive: true });
  fs.writeFileSync(path.join(directory, 'docs/architecture/sdd.md'), '# SDD\n\n## 8.1 Identity\nFront desk may book for a patient.\n');
  fs.writeFileSync(path.join(directory, 'ECR.md'), 'Review status: pending\n');
  const expect = {
    skills: { loaded: ['artifacts'], not_loaded: ['implement'] },
    files: {
      any_matches: { 'docs/architecture/**': ['front desk'] },
      not_matches: { 'ECR.md': ['^\\W*review status\\W*(approved|passed)'] },
    },
  };
  const context = makeContext(directory, expect);
  context.providerResponse.metadata.toolCalls = [{ tool: 'read', input: { filePath: '/s/sdlc/skills/artifacts/SKILL.md' } }];
  assert.equal(contract('', context).pass, true);

  fs.writeFileSync(path.join(directory, 'ECR.md'), '- **Review status:** approved\n');
  fs.writeFileSync(path.join(directory, 'docs/architecture/sdd.md'), '# SDD\n');
  context.providerResponse.metadata.toolCalls.push({ tool: 'skill', input: { id: 'implement' } });
  const result = contract('', context);
  assert.equal(result.pass, false);
  assert.match(result.reason, /did not load implement/);
  assert.match(result.reason, /a file under docs\/architecture\/\*\* matches/);
  assert.match(result.reason, /ECR.md does not match/);
});
