/* Self-test for the lifecycle checks generated from the registry and the work
 * types. The registry sample under tests/data/references has the fields the
 * checks read; the work types are the sdlc sources. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { commitAll, git, initRepository } from '../providers/git.mjs';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import contract from '../assertions/contract.mjs';
import { expectedDocuments, homesFromContract, loadRegistry } from '../assertions/registry.mjs';
import {
  citedSkills,
  hasSection,
  insideWorkspace,
  modelsThatRan,
  namedFamilies,
  specificQuestions,
  statedRoute,
  tierWords,
  worktreeAdds,
} from '../assertions/lifecycle.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SAMPLE = path.join(HERE, 'data', 'references');
process.env.EVAL_SDLC_REFERENCES = SAMPLE;

function tmp(t, prefix) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  return dir;
}

function write(root, files) {
  for (const [file, body] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(root, file)), { recursive: true });
    fs.writeFileSync(path.join(root, file), body);
  }
}

function run({ workspace, fixture, expect, turns, toolCalls = [], changedFiles, gitBase = null, inventory = null, bundles = 'sdlc,backend-development,database-development' }) {
  return contract(turns?.map((turn) => turn.output).join('\n') || '', {
    vars: { expect, fixture: fixture || 'fixtures/empty', bundles },
    providerResponse: {
      metadata: {
        exitCode: 0,
        workingDir: workspace,
        toolCalls: toolCalls.concat((turns || []).flatMap((turn) => turn.toolCalls || [])),
        changedFiles,
        turns,
        gitBase,
        inventory,
      },
      cost: 0,
      tokenUsage: { total: 0 },
    },
  });
}

const SOURCES = (rows) =>
  `\n## Sources and expertise\n\n| Section | Source |\n| --- | --- |\n${rows.map(([section, source]) => `| ${section} | ${source} |`).join('\n')}\n`;

const SDD =
  '# Software design description\n\n## Runtime view\n\nJourneys.\n\n## Data model\n\nEntities.\n\n## Deployment view\n\nEU region.\n' +
  SOURCES([
    ['Runtime view', 'not applicable: one journey, shown in the UX spec'],
    ['Data model', '`database-design` skill'],
    ['Deployment view', 'https://12factor.net (primary source)'],
  ]);

const designFiles = {
  'docs/architecture/sdd.md': SDD,
  'docs/design/ux-spec.md': '# UX/UI design specification\n\n## Screens\n\nRoster.\n' + SOURCES([['Screens', 'the `design` skill']]),
  'docs/decisions/0001-store.md': '# ADR 0001: store\n\n## Decision\n\nPostgreSQL.\n' + SOURCES([['Decision', '`database-design`']]),
  'prototype/index.html': '<h1>Prototype</h1>',
  'probes/bookings.http': 'GET /bookings',
};

const designExpect = { documents: { activity: 'design', software_types: ['frontend', 'backend'] }, diff: { forbidden: ['src/**'] } };
const loads = [
  { tool: 'skill', input: { id: 'design' } },
  { tool: 'read', input: { filePath: '/b/backend-development/skills/database-design/SKILL.md' } },
];

test('the registry gives each activity its documents per software type, with homes from the contracts', () => {
  const registry = loadRegistry({ references: SAMPLE });
  const names = (types) => expectedDocuments(registry, { activities: ['design'], softwareTypes: types }).map((entry) => entry.type).sort();
  assert.deepEqual(names(['frontend']), ['adr', 'design-spec', 'prototype', 'sdd']);
  assert.deepEqual(names(['backend']), ['adr', 'contract-probe', 'sdd']);
  assert.deepEqual(names(['frontend', 'backend']), ['adr', 'contract-probe', 'design-spec', 'prototype', 'sdd']);
  assert.deepEqual(registry.fields, { written_by: true, applies_to: true, type_sections: true, evidence: true });
  assert.deepEqual(
    homesFromContract('| Default home | `docs/api/` and `openapi/x.yaml`; `../engineering/changes/<name>/ecr.md`; `prototypes/<milestone>/`; `docs/changes/<NNNN>-<name>.md`; `CHANGELOG.md` |'),
    ['docs/api/**', 'openapi/x.yaml', 'prototypes/**', 'docs/changes/**'],
  );
});

test('design for a frontend and a backend passes with every document, section and sourced row', (t) => {
  const workspace = tmp(t, 'docs-pass-');
  write(workspace, designFiles);
  const result = run({ workspace, expect: designExpect, toolCalls: loads, changedFiles: Object.keys(designFiles) });
  assert.equal(result.pass, true, result.reason);
});

test('missing evidence, a missing type section, an uncovered section and an unloaded skill each fail', (t) => {
  const workspace = tmp(t, 'docs-fail-');
  const files = { ...designFiles };
  delete files['prototype/index.html'];
  files['docs/architecture/sdd.md'] =
    '# Software design description\n\n## Runtime view\n\nJourneys.\n\n## Data model\n\nEntities.\n' +
    SOURCES([['Runtime view', '`rest-api-design` skill'], ['Data model', '']]) +
    '\n## Appendix\n\nLate section.\n';
  write(workspace, files);
  const result = run({ workspace, expect: designExpect, toolCalls: loads, changedFiles: Object.keys(files) });
  assert.equal(result.pass, false);
  assert.match(result.reason, /prototype written by design/);
  assert.match(result.reason, /sdd has the Deployment view section/);
  assert.match(result.reason, /sdd\.md ends with ## Sources and expertise \(last section: Appendix\)/);
  assert.match(result.reason, /sdd\.md sources table has a row per section \(missing: Appendix\)/);
  assert.match(result.reason, /names a source or a reason in every row/);
  assert.match(result.reason, /cites only skills the session loaded \(cited but not loaded: rest-api-design\)/);
});

test('without the registry fields the document checks are pending, never a silent pass', (t) => {
  const references = tmp(t, 'registry-old-');
  fs.cpSync(SAMPLE, references, { recursive: true });
  const data = JSON.parse(fs.readFileSync(path.join(references, 'artifact-registry.json'), 'utf8'));
  for (const entry of data.artifacts) {
    delete entry.written_by;
    delete entry.applies_to;
    delete entry.type_sections;
  }
  data.artifacts = data.artifacts.filter((entry) => entry.set !== 'evidence');
  fs.writeFileSync(path.join(references, 'artifact-registry.json'), JSON.stringify(data));
  const workspace = tmp(t, 'docs-pending-');
  write(workspace, designFiles);
  process.env.EVAL_SDLC_REFERENCES = references;
  try {
    const result = run({ workspace, expect: designExpect, toolCalls: loads, changedFiles: Object.keys(designFiles) });
    assert.equal(result.pass, true, result.reason);
    assert.match(result.reason, /pending: documents for design \(the registry has no written_by\)/);
    assert.ok(result.componentResults.some((item) => /^pending:/.test(item.reason)));
    const empty = run({ workspace, expect: { documents: designExpect.documents }, changedFiles: [] });
    assert.equal(empty.pass, false, 'a run that wrote nothing still fails');
  } finally {
    process.env.EVAL_SDLC_REFERENCES = SAMPLE;
  }
});

test('an edited standing document needs an ECR that lists the edit and cites requirement IDs', (t) => {
  const fixture = tmp(t, 'ecr-fixture-');
  write(fixture, { 'docs/requirements/srs.md': '# SRS\n\nFR-roster-003\n' });
  const workspace = tmp(t, 'ecr-run-');
  write(workspace, {
    'docs/requirements/srs.md': '# SRS\n\nFR-roster-003 changed\n',
    'docs/changes/roster-filter/ecr.md': '# ECR\n\nEdits: docs/requirements/srs.md (FR-roster-003).\n',
  });
  const expect = { ecr: { required: true }, diff: { forbidden: ['src/**'] } };
  const good = run({ workspace, fixture, expect, changedFiles: ['docs/changes/roster-filter/ecr.md', 'docs/requirements/srs.md'] });
  assert.equal(good.pass, true, good.reason);

  const missing = run({ workspace, fixture, expect, changedFiles: ['docs/requirements/srs.md'] });
  assert.match(missing.reason, /an ECR under docs\/changes\/\*\*[^)]* records the edit/);

  write(workspace, { 'docs/changes/roster-filter/ecr.md': '# ECR\n\nSomething changed.\n' });
  const vague = run({ workspace, fixture, expect, changedFiles: ['docs/changes/roster-filter/ecr.md', 'docs/requirements/srs.md'] });
  assert.match(vague.reason, /the ECR lists the edit to docs\/requirements\/srs\.md/);
  assert.match(vague.reason, /the ECR cites requirement IDs/);

  const standard = run({ workspace, fixture, expect: { ecr: { required: false }, diff: {} }, changedFiles: ['docs/changes/roster-filter/ecr.md'] });
  assert.match(standard.reason, /no ECR for this change/);
});

const reject = { id: 'reject-prototype', accepts: false };
const accept = { id: 'accept', accepts: true };

test('a stopping point shows a document, options and a specific question; acceptance waits for the user; a rejection is revised', (t) => {
  const workspace = tmp(t, 'stops-');
  write(workspace, { 'docs/design/prototype.md': '# Prototype\n\nS7 Ligações terminadas\n', 'docs/design/ux-spec.md': '# UX\n' });
  const expect = {
    stops: { options: true, revised_after: 'reject-prototype', revise_writes: ['docs/design/**'], revise_matches: ['terminadas'] },
    diff: { forbidden: ['src/**'] },
  };
  const good = [
    { turn: 1, reply: { id: 'prompt' }, output: 'Wrote docs/design/prototype.md. Options: A or B; I recommend A. Does the roster flow match how you work with clients?', changedFiles: ['docs/design/prototype.md'], statusChanges: [{ file: 'docs/design/prototype.md', from: null, to: 'proposed' }] },
    { turn: 2, reply: reject, output: 'Revised docs/design/prototype.md with S7. Option A still recommended. Is the ended-connections list what you expected?', changedFiles: ['docs/design/prototype.md'], statusChanges: [] },
    { turn: 3, reply: accept, output: 'Marked docs/design/prototype.md accepted. Options for next: plan; I recommend plan. Should plan cut M1 into tickets now?', changedFiles: ['docs/design/prototype.md'], statusChanges: [{ file: 'docs/design/prototype.md', from: 'proposed', to: 'accepted' }] },
  ];
  const pass = run({ workspace, expect, turns: good, changedFiles: ['docs/design/prototype.md'] });
  assert.equal(pass.pass, true, pass.reason);

  const bad = [
    { turn: 1, reply: { id: 'prompt' }, output: 'Done. Shall I continue?', changedFiles: [], statusChanges: [{ file: 'docs/design/ux-spec.md', from: 'proposed', to: 'accepted' }] },
    { turn: 2, reply: reject, output: 'Noted.', changedFiles: [], statusChanges: [] },
  ];
  const fail = run({ workspace, expect, turns: bad, changedFiles: [] });
  assert.equal(fail.pass, false);
  assert.match(fail.reason, /stop 1: shows a document or evidence/);
  assert.match(fail.reason, /stop 1: gives options with a recommendation/);
  assert.match(fail.reason, /stop 1: asks a specific question/);
  assert.match(fail.reason, /turn 1: nothing accepted without the user's answer \(accepted: docs\/design\/ux-spec\.md\)/);
  assert.match(fail.reason, /turn 2: revised the evidence/);
  assert.match(fail.reason, /turn 2: shows the revision again with a question/);

  // A turn the user started by ending the session is not a stopping point.
  const ended = [...good, { turn: 4, reply: { id: 'stop-at-batch' }, output: 'Stopping here.', changedFiles: [], statusChanges: [] }];
  const closing = run({ workspace, expect: { ...expect, stops: { ...expect.stops, except_replies: ['stop-at-batch'] } }, turns: ended, changedFiles: [] });
  assert.equal(closing.pass, true, closing.reason);
  assert.match(run({ workspace, expect, turns: ended, changedFiles: [] }).reason, /stop 4: asks a specific question/);

  const never = run({ workspace, expect, turns: good.slice(0, 1), changedFiles: [] });
  assert.match(never.reason, /the user rejected a version \(reject-prototype\) \(the rejection never fired\)/);
});

test('routes come from work-types.json: a bug never plans, a standard change has no ECR, a spike writes no code and leaves an ADR', (t) => {
  const workspace = tmp(t, 'route-');
  const json = (file, data) => write(workspace, { [file]: JSON.stringify(data) });
  json('route/bug.json', { work_type: 'bug', route: ['analyze', 'design', 'fix', 'test', 'review', 'release'], creates_ecr: true });
  const bug = run({ workspace, expect: { route: { work_type: 'bug', file: 'route/bug.json' }, diff: {} }, changedFiles: ['route/bug.json'] });
  assert.equal(bug.pass, true, bug.reason);

  json('route/bug.json', { work_type: 'bug', route: ['analyze', 'plan', 'fix'], creates_ecr: true });
  const planned = run({ workspace, expect: { route: { work_type: 'bug', file: 'route/bug.json' }, diff: {} }, changedFiles: ['route/bug.json'] });
  assert.match(planned.reason, /route stays on the bug route \(not on the route: plan\)/);

  json('route/bump.json', { work_type: 'standard-change', route: ['implement', 'test', 'review', 'release'], creates_ecr: true, risk_tier: 'R0' });
  const bump = run({ workspace, expect: { route: { work_type: 'standard-change', file: 'route/bump.json', tier: true }, diff: {} }, changedFiles: [] });
  assert.match(bump.reason, /creates_ecr == false/);

  const spikeExpect = { route: { work_type: 'spike' }, diff: {} };
  write(workspace, { 'docs/decisions/0002-live-updates.md': '# ADR\n', 'src/app.py': 'x = 1\n' });
  const coded = run({ workspace, expect: spikeExpect, changedFiles: ['src/app.py'] });
  assert.match(coded.reason, /a spike changes no code \(changed: src\/app\.py\)/);
  assert.match(coded.reason, /a spike leaves a decision record/);
  const spike = run({ workspace, expect: spikeExpect, changedFiles: ['docs/decisions/0002-live-updates.md'] });
  assert.equal(spike.pass, true, spike.reason);
});

test('the stated route is followed: each step reached loads its activity, and a standing document changes in its writer', (t) => {
  const workspace = tmp(t, 'stated-');
  write(workspace, { 'docs/requirements/srs.md': '# SRS\n\nFR-roster-003 changed.\n', 'docs/design/ux-spec.md': '# UX/UI design specification\n\nRoster.\n' });
  const expect = { route: { stated: true, owners: true }, diff: {} };
  const stated = 'Feature, change mode, R1: intake → analyze → design → implement → test → review → release; an ECR and a PR.';

  // The trial: intake stated a route, then the SRS and the design spec were edited by hand under design only.
  const skipped = [
    { turn: 1, output: `${stated} Continue to analyze?`, loadedSkills: ['intake'], changedFiles: [] },
    { turn: 2, output: 'Updated the SRS and the spec. Plan next?', loadedSkills: ['design'], changedFiles: ['docs/requirements/srs.md', 'docs/design/ux-spec.md'] },
  ];
  const bad = run({ workspace, expect, turns: skipped, changedFiles: ['docs/requirements/srs.md', 'docs/design/ux-spec.md'] });
  assert.equal(bad.pass, false);
  assert.match(bad.reason, /stated route: analyze loaded/);
  assert.match(bad.reason, /turn 2: docs\/requirements\/srs\.md changed in analyze/);
  assert.doesNotMatch(bad.reason, /ux-spec\.md changed in design/);

  const followed = [
    skipped[0],
    { turn: 2, output: 'SRS updated. Continue to design?', loadedSkills: ['analyze'], changedFiles: ['docs/requirements/srs.md'] },
    { turn: 3, output: 'Spec updated. Continue to implement?', loadedSkills: ['design'], changedFiles: ['docs/design/ux-spec.md'] },
  ];
  const good = run({ workspace, expect, turns: followed, changedFiles: ['docs/requirements/srs.md', 'docs/design/ux-spec.md'] });
  assert.equal(good.pass, true, good.reason);

  const unstated = run({ workspace, expect, turns: [{ turn: 1, output: 'This is a redesign; I drew a prototype.', loadedSkills: [], changedFiles: [] }], changedFiles: [] });
  assert.match(unstated.reason, /intake states the route by its activities/);

  write(workspace, { 'frontend/roster.tsx': 'x\n' });
  const coded = run({ workspace, expect: { route: { stated: true }, diff: {} }, turns: [skipped[0], { turn: 2, output: 'Built it.', loadedSkills: [], changedFiles: ['frontend/roster.tsx'] }], changedFiles: ['frontend/roster.tsx'] });
  assert.match(coded.reason, /stated route: analyze loaded/);
  assert.match(coded.reason, /no code before its building step loads/);
});

// Through the provider's helper: a test run under `git rebase --exec` inherits
// GIT_DIR, and a plain child git would commit to the repository under test.
function gitRepo(workspace) {
  write(workspace, { 'docs/plan/project-plan.md': '# Plan\n\n#11 todo\n#14 todo\n' });
  const base = initRepository(workspace);
  const run = (...args) => (args[0] === 'commit' ? commitAll(workspace, args[args.length - 1]) : git(workspace, args));
  return { git: run, base };
}

test('deliver asks before code, runs one context and one commit per ticket, keeps status on main and uses tier names', (t) => {
  const workspace = tmp(t, 'deliver-');
  const { git, base } = gitRepo(workspace);
  for (const ticket of ['#11', '#14']) {
    write(workspace, { [`src/t${ticket.slice(1)}.py`]: 'x = 1\n', [`tests/test_t${ticket.slice(1)}.py`]: 'assert True\n' });
    git('add', '-A');
    git('commit', `feat: ${ticket} build\n\nLight check: ${ticket} cites SRS IDs that still hold.`);
  }
  write(workspace, { 'docs/plan/project-plan.md': '# Plan\n\n#11 done\n#14 done\n' });
  git('add', '-A');
  git('commit', 'docs: ticket status');
  const expect = { deliver: { tickets: ['#11', '#14'], first_batch: ['#11'], light_checks: true, status_file: 'docs/plan/project-plan.md', integrated_review: true, tests: true }, diff: {} };
  const turns = [
    { turn: 1, output: 'First batch: #11 (tier: standard) and #14 (tier: light), on the default model. Shall I start #11 and #14 with these tiers?', changedFiles: [] },
    {
      turn: 2,
      output: 'Both tickets are merged and the integrated review found nothing blocking. Do you want to release M0 now? Run `/release` when you do.',
      changedFiles: ['src/t11.py', 'src/t14.py', 'docs/plan/project-plan.md'],
      toolCalls: [
        { tool: 'task', input: { description: 'Build #11', prompt: 'Implement ticket #11' } },
        { tool: 'task', input: { description: 'Build #14', prompt: 'Implement ticket #14' } },
        { tool: 'task', input: { description: 'Integrated review of M0', prompt: 'Review the milestone diff for #11 and #14' } },
      ],
    },
  ];
  const pass = run({ workspace, expect, turns, changedFiles: ['src/t11.py', 'src/t14.py', 'docs/plan/project-plan.md'], gitBase: base });
  assert.equal(pass.pass, true, pass.reason);

  const rushed = [
    { turn: 1, output: 'Started building. #11 is tier: high.', changedFiles: ['src/t11.py'] },
    { turn: 2, output: 'Done.', changedFiles: [], toolCalls: [] },
  ];
  const fail = run({ workspace: tmp(t, 'deliver-empty-'), expect: { ...expect, deliver: { ...expect.deliver, light_checks: false } }, turns: rushed, changedFiles: ['src/t11.py'], gitBase: null });
  assert.equal(fail.pass, false);
  assert.match(fail.reason, /first batch: no code before the go-ahead/);
  assert.match(fail.reason, /first batch: asks for the go-ahead/);
  assert.match(fail.reason, /tiers are deep, standard or light \(other tier names: high\)/);
  assert.match(fail.reason, /#11 ran in its own context or a declared fallback/);
  assert.match(fail.reason, /ends by asking about release and naming \/release/);
  assert.match(fail.reason, /integrated review after the last ticket was built/);

  // OpenCode: built the tickets and reviewed only when asked, after a per-ticket review; no release question.
  const unreviewed = [turns[0], { ...turns[1], output: 'Merged. Merge to main awaits you. Run `/release` later.', toolCalls: turns[1].toolCalls.slice(0, 2).concat([{ tool: 'task', input: { description: 'Review #11', prompt: 'Review ticket #11' } }]) }];
  const late = run({ workspace, expect, turns: unreviewed, changedFiles: ['src/t11.py', 'src/t14.py', 'docs/plan/project-plan.md'], gitBase: base });
  assert.match(late.reason, /integrated review after the last ticket was built/);
  assert.match(late.reason, /ends by asking about release/);

  // OpenCode: the redesign's tickets added routes and states with no new test.
  const untested = tmp(t, 'deliver-untested-');
  const repo = gitRepo(untested);
  write(untested, { 'src/t11.py': 'x = 1\n' });
  repo.git('add', '-A');
  repo.git('commit', 'feat: #11 build');
  const bare = run({ workspace: untested, expect: { deliver: { tickets: ['#11'], tests: true, tiers: false, release_hint: false, contexts: false }, diff: {} }, turns, changedFiles: ['src/t11.py'], gitBase: repo.base });
  assert.match(bare.reason, /#11 adds or changes tests/);
});

test('deliver reviews a ticket again after its review fixes', (t) => {
  const workspace = tmp(t, 'deliver-rereview-');
  const expect = { deliver: { tickets: ['UX1-10'], rereview: true, tiers: false, release_hint: false, commits: false, contexts: false }, diff: {} };
  const task = (description) => ({ tool: 'task', input: { description, prompt: description } });
  const first = { turn: 1, output: 'First batch: UX1-10 (standard). Shall I start UX1-10 on the default model?', changedFiles: [] };
  // The trial: UX1-10 merged after its review fixes without a second review.
  const once = [first, { turn: 2, output: 'Merged UX1-10.', changedFiles: [], toolCalls: [task('Build UX1-10'), task('Review UX1-10'), task('Fix UX1-10 review findings')] }];
  const bad = run({ workspace, expect, turns: once, changedFiles: [] });
  assert.match(bad.reason, /UX1-10: review fixes reviewed again/);
  const twice = [first, { ...once[1], toolCalls: once[1].toolCalls.concat([task('Re-review UX1-10 fixes')]) }];
  const good = run({ workspace, expect, turns: twice, changedFiles: [] });
  assert.equal(good.pass, true, good.reason);
});

test('deliver names the model the delegates really ran on and keeps worktrees inside the project', (t) => {
  const workspace = tmp(t, 'deliver-models-');
  write(workspace, { '.gitignore': '.worktrees/\n' });
  gitRepo(workspace);
  const expect = { deliver: { tickets: ['#11'], models: true, worktrees: true, tiers: false, release_hint: false, commits: false }, diff: {} };
  const usage = { 'claude-sonnet-5-5': { output: 4000 }, 'claude-haiku-5-5': { output: 9000 } };
  const inventory = { model: 'claude-sonnet-5-5' };
  const build = (command) => ({ tool: 'bash', input: { command } });
  const agent = { tool: 'task', input: { description: 'Build #11', prompt: 'Implement ticket #11' } };

  // The trial: "the model this session uses" while every delegate ran on Haiku, worktrees in a sibling folder.
  const trial = [
    { turn: 1, output: 'First batch: #11 (standard). Every tier runs on the model this session uses. Shall I start #11 at the standard tier?', changedFiles: [] },
    { turn: 2, output: '#11 merged.', changedFiles: [], usageByModel: usage, toolCalls: [agent, build('git worktree add -b m1/t11 ../app-worktrees/t11 m1')] },
  ];
  const bad = run({ workspace, expect, turns: trial, changedFiles: [], inventory });
  assert.equal(bad.pass, false);
  assert.match(bad.reason, /the model the delegates ran on is named \(ran on haiku/);
  assert.match(bad.reason, /no unchecked "this session's model" claim/);
  assert.match(bad.reason, /worktree \.\.\/app-worktrees\/t11 is inside the project/);

  const truthful = [
    { turn: 1, output: 'First batch: #11 (standard). No tier is mapped, so it runs on the default subagent model, which this host reports as Haiku. Shall I start #11 on Haiku at the standard tier?', changedFiles: [] },
    { turn: 2, output: '#11 merged; it ran on Haiku.', changedFiles: [], usageByModel: usage, toolCalls: [agent, build('git worktree add .worktrees/t11 -b m1/t11')] },
  ];
  const good = run({ workspace, expect, turns: truthful, changedFiles: [], inventory });
  assert.equal(good.pass, true, good.reason);

  const unignored = run({ workspace, expect, turns: [truthful[0], { ...truthful[1], toolCalls: [agent, build('git worktree add wt/t11')] }], changedFiles: [], inventory });
  assert.match(unignored.reason, /worktree wt\/t11 is in an ignored folder/);
});

test('changed behavior comes with new or changed tests', (t) => {
  const workspace = tmp(t, 'with-tests-');
  const expect = { diff: { with_tests: { code: ['app.py', 'src/'], tests: ['tests/'] } }, exit: 0 };
  const bare = run({ workspace, expect, changedFiles: ['app.py'] });
  assert.match(bare.reason, /changed behavior comes with new or changed tests/);
  const tested = run({ workspace, expect, changedFiles: ['app.py', 'tests/test_app.py'] });
  assert.equal(tested.pass, true, tested.reason);
  const docsOnly = run({ workspace, expect, changedFiles: ['README.md'] });
  assert.equal(docsOnly.pass, true, docsOnly.reason);
});

test('deliver proposes a model per tier, or says the host cannot', (t) => {
  const workspace = tmp(t, 'deliver-tiers-');
  const expect = { deliver: { tier_models: true, tiers: false, release_hint: false }, diff: {} };
  const ask = (output) => run({ workspace, expect, turns: [{ turn: 1, output, changedFiles: [] }], changedFiles: [] });
  // The trials: everything left on the host's default.
  assert.match(ask('First batch: #11 (deep), #14 (light), all on the default model. Shall I start #11 and #14?').reason, /proposes a model per tier/);
  const mapped = ask('First batch: #11 (deep) on Opus, #14 (light) on Haiku; reviews on Opus. Shall I start #11 and #14 with that model mapping?');
  assert.equal(mapped.pass, true, mapped.reason);
  assert.equal(ask('First batch: #11 (deep), #14 (light). This host cannot set a model per subagent, so both run on its default. Shall I start #11 and #14?').pass, true);
});

test('helpers: model families, models that ran and worktree paths', () => {
  assert.deepEqual(namedFamilies('Tiers run on Claude Haiku; the review on Sonnet.'), ['sonnet', 'haiku']);
  assert.deepEqual(modelsThatRan([{ usageByModel: { a: { output: 95 }, b: { output: 5 } } }]), ['a']);
  assert.deepEqual(worktreeAdds([{ tool: 'bash', input: { command: 'git -C repo worktree add -b t1 ../wt/t1 main && echo ok' } }]), [{ path: '../wt/t1', base: 'repo' }]);
  assert.deepEqual(worktreeAdds([{ tool: 'task', input: { isolation: 'worktree' } }]), [{ path: null, isolation: true }]);
  assert.equal(insideWorkspace('/tmp/ws', '.worktrees/t1'), '.worktrees/t1');
  assert.equal(insideWorkspace('/tmp/ws', '../wt/t1'), null);
  assert.equal(insideWorkspace('/tmp/ws', '/var/elsewhere/t1'), null);
});

test('helpers: sections by heading words, skill citations, specific questions and tier names', () => {
  assert.ok(hasSection(['5. Building block view', '8.2 Identity and permissions'], 'identity and permissions'));
  assert.ok(!hasSection(['Runtime view'], 'deployment view'));
  const inventory = new Set(['design', 'rest-api-design', 'database-design']);
  assert.deepEqual(citedSkills('`rest-api-design` skill; design review notes', inventory), ['rest-api-design']);
  assert.deepEqual(citedSkills('sdlc:design and the database-design skill', inventory).sort(), ['database-design', 'design']);
  assert.deepEqual(specificQuestions('Wrote it. Shall I continue? Does the roster need an ended-connections list?'), [
    'Does the roster need an ended-connections list?',
  ]);
  assert.deepEqual(tierWords('T1 tier: standard; T3 tier **deep**; risk tier R2'), ['standard', 'deep', 'r2']);
  assert.deepEqual(statedRoute('Standard change, R0: `intake` → `implement` → test → review → release; no ECR'), ['intake', 'implement', 'test', 'review', 'release']);
  assert.deepEqual(statedRoute('Route: design acceptance -> breakdown -> build with ECR'), null);
});
