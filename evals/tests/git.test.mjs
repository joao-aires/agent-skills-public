/* Git in a workspace never reaches the repository that runs the suite, even
 * when the caller exported GIT_DIR (hooks, `git rebase --exec`). */
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { agentGitEnv, git, initRepository } from '../providers/git.mjs';
import { agentEnv } from '../providers/session.mjs';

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

test('the agent environment drops every GIT_* variable but the two that isolate its configuration', () => {
  const base = { PATH: '/bin', HOME: '/home/user', GIT_DIR: '/repo/.git', GIT_WORK_TREE: '/repo', GIT_INDEX_FILE: '/repo/.git/index', GIT_AUTHOR_NAME: 'x', GIT_CONFIG_GLOBAL: '/home/user/.gitconfig' };
  for (const env of [agentGitEnv(base), agentEnv(base, { workspace: '/work', home: '/run/home', extra: { GIT_EXEC_PATH: '/x', XDG_CACHE_HOME: '/cache' } })]) {
    assert.deepEqual(Object.keys(env).filter((key) => key.startsWith('GIT_')).sort(), ['GIT_CONFIG_GLOBAL', 'GIT_CONFIG_NOSYSTEM']);
    assert.equal(env.GIT_CONFIG_NOSYSTEM, '1');
    assert.equal(env.GIT_CONFIG_GLOBAL, '/dev/null');
    assert.equal(env.PATH, '/bin');
  }
  const agent = agentEnv(base, { workspace: '/work', home: '/run/home', extra: { XDG_CACHE_HOME: '/cache' } });
  assert.equal(agent.HOME, '/run/home');
  assert.equal(agent.PWD, '/work');
  assert.equal(agent.XDG_CACHE_HOME, '/cache');
  const set = { ...base, CONDITOR_BOOTSTRAP: 'off', CONDITOR_SKILL_PATHS: '/mine' };
  assert.deepEqual(Object.keys(agentEnv(set, { workspace: '/work' })).filter((key) => key.startsWith('CONDITOR_')), [],
    'the caller\'s Conditor overrides stay out of the run');
  assert.equal(agentEnv(set, { workspace: '/work', extra: { CONDITOR_BOOTSTRAP: 'on' } }).CONDITOR_BOOTSTRAP, 'on');
  assert.equal(agentEnv(base, { workspace: '/work' }).HOME, '/home/user', 'EVAL_REAL_HOME keeps the real home');
});
