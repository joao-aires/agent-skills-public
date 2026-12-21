/* Git in a copied workspace, never in the repository that runs the suite.
 * Git exports GIT_DIR and friends to hooks and `git rebase --exec`; a child git
 * that inherits them writes to that repository instead of the workspace. */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';

export function gitEnv(env = process.env) {
  const clean = { ...env };
  for (const key of Object.keys(clean)) if (key.startsWith('GIT_')) delete clean[key];
  return clean;
}

// The environment an agent process gets: no inherited GIT_* variable can point
// its git at another repository, and no system or user git configuration
// applies. The two variables set here are the only GIT_* keys it carries.
export function agentGitEnv(env = process.env) {
  return { ...gitEnv(env), GIT_CONFIG_NOSYSTEM: '1', GIT_CONFIG_GLOBAL: '/dev/null' };
}

export function git(cwd, args) {
  return spawnSync('git', args, { cwd, env: gitEnv(), encoding: 'utf8' });
}

// Commits carry a fixed identity through -c, so no configuration is written.
const IDENTITY = ['-c', 'user.email=eval@example.invalid', '-c', 'user.name=Eval fixture'];

export function commitAll(cwd, message) {
  return git(cwd, [...IDENTITY, 'commit', '-q', '--allow-empty', '-m', message]);
}

// Make `cwd` a repository on `main` with one commit, and prove the repository
// is the workspace itself before anything is committed.
export function initRepository(cwd, message = 'fixture') {
  const init = git(cwd, ['init', '-q', '-b', 'main']);
  if (init.status !== 0) throw new Error(`git init failed: ${init.stderr}`);
  const top = git(cwd, ['rev-parse', '--show-toplevel']).stdout.trim();
  if (fs.realpathSync(top) !== fs.realpathSync(cwd)) throw new Error(`git resolved ${top}, not the workspace ${cwd}`);
  const add = git(cwd, ['add', '-A']);
  if (add.status !== 0) throw new Error(`git add failed: ${add.stderr}`);
  const commit = commitAll(cwd, message);
  if (commit.status !== 0) throw new Error(`git commit failed: ${commit.stderr}`);
  return git(cwd, ['rev-parse', 'HEAD']).stdout.trim();
}

// With no global configuration the agent has no identity; its commits in a
// fixture repository use this one, set locally in the copied workspace.
export function configureIdentity(cwd) {
  for (const [key, value] of [['user.email', 'eval@example.invalid'], ['user.name', 'Eval fixture']]) {
    const set = git(cwd, ['config', '--local', key, value]);
    if (set.status !== 0) throw new Error(`git config ${key} failed: ${set.stderr}`);
  }
}
