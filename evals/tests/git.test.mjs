/* Git in a workspace never reaches the repository that runs the suite, even
 * when the caller exported GIT_DIR (hooks, `git rebase --exec`). */
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { git, initRepository } from '../providers/git.mjs';

test('a workspace repository ignores an inherited GIT_DIR and writes no configuration', (t) => {
  const outer = fs.mkdtempSync(path.join(os.tmpdir(), 'git-outer-'));
  const inner = fs.mkdtempSync(path.join(os.tmpdir(), 'git-inner-'));
  t.after(() => {
    fs.rmSync(outer, { recursive: true, force: true });
    fs.rmSync(inner, { recursive: true, force: true });
  });
  fs.writeFileSync(path.join(outer, 'keep.txt'), 'outer\n');
  const outerHead = initRepository(outer, 'outer');
  const outerConfig = fs.readFileSync(path.join(outer, '.git', 'config'), 'utf8');
  fs.writeFileSync(path.join(inner, 'docs.md'), 'inner\n');
  const saved = process.env.GIT_DIR;
  process.env.GIT_DIR = path.join(outer, '.git');
  try {
    const innerHead = initRepository(inner);
    assert.notEqual(innerHead, outerHead);
    assert.ok(fs.existsSync(path.join(inner, '.git')));
  } finally {
    if (saved === undefined) delete process.env.GIT_DIR;
    else process.env.GIT_DIR = saved;
  }
  assert.equal(git(outer, ['rev-parse', 'HEAD']).stdout.trim(), outerHead);
  assert.equal(git(outer, ['log', '--format=%s']).stdout.trim(), 'outer');
  assert.equal(fs.readFileSync(path.join(outer, '.git', 'config'), 'utf8'), outerConfig);
  assert.doesNotMatch(outerConfig, /bare = true|user\./);
});
