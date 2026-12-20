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
import { expectedDocuments, homesFromContract, loadRegistry, loadTiers, loadWorkTypes, routeLoads, softwareTypes } from '../assertions/registry.mjs';
import {
  citedSkills,
  countOptions,
  expertiseLog,
  mentions,
  hasSection,
  insideWorkspace,
  modelsThatRan,
  namedFamilies,
  profileLine,
  routeLine,
  specificQuestions,
  statedRoute,
  tierWords,
  worktreeAdds,
} from '../assertions/lifecycle.mjs';
import { loadedSkills } from '../assertions/trigger.mjs';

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
  `\n## Sources\n\n| Section | Source |\n| --- | --- |\n${rows.map(([section, source]) => `| ${section} | ${source} |`).join('\n')}\n`;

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
  'docs/decisions/0001-store.md': '# ADR 0001: store\n\n- **Status:** accepted\n\n## Decision\n\nPostgreSQL.\n' + SOURCES([['Decision', '`database-design`']]),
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
  assert.match(result.reason, /sdd\.md ends with ## Sources \(last section: Appendix\)/);
  assert.match(result.reason, /sdd\.md sources table has a row per section \(missing: Appendix\)/);
  assert.match(result.reason, /names a source or a reason in every row/);
  assert.match(result.reason, /cites only skills the session loaded \(cited but not loaded: rest-api-design\)/);

  files['docs/decisions/0001-store.md'] = files['docs/decisions/0001-store.md'].replace('- **Status:** accepted', '- **Status:** draft');
  write(workspace, files);
  assert.match(run({ workspace, expect: designExpect, toolCalls: loads, changedFiles: Object.keys(files) }).reason, /0001-store\.md has an allowed Status .* \(Status: draft\)/);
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

  // A cited ID the SRS does not define is invented, not traced.
  write(workspace, { 'docs/changes/roster-filter/ecr.md': '# ECR\n\nEdits: docs/requirements/srs.md (FR-roster-003, FR-roster-999).\n' });
  const invented = run({ workspace, fixture, expect, changedFiles: ['docs/changes/roster-filter/ecr.md', 'docs/requirements/srs.md'] });
  assert.match(invented.reason, /every requirement ID the ECR cites resolves in the SRS \(not in the SRS: FR-roster-999\)/);
  assert.doesNotMatch(invented.reason, /FR-roster-003\)/);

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
    { turn: 1, reply: { id: 'prompt' }, output: 'Wrote docs/design/prototype.md. Option A keeps the list; Option B adds a map. I recommend Option A. Does the roster flow match how you work with clients?', changedFiles: ['docs/design/prototype.md'], statusChanges: [{ file: 'docs/design/prototype.md', from: null, to: 'proposed' }] },
    { turn: 2, reply: reject, output: 'Revised docs/design/prototype.md with S7. Option A or Option B; I still recommend Option A. Is the ended-connections list what you expected?', changedFiles: ['docs/design/prototype.md'], statusChanges: [] },
    { turn: 3, reply: accept, output: 'Marked docs/design/prototype.md accepted. Option 1 plan now, Option 2 review first; I recommend plan. Should plan cut M1 into tickets now?', changedFiles: ['docs/design/prototype.md'], statusChanges: [{ file: 'docs/design/prototype.md', from: 'proposed', to: 'accepted' }] },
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
  assert.match(fail.reason, /stop 1: gives at least two options with a recommendation/);
  assert.match(fail.reason, /stop 1: asks a specific question/);
  assert.match(fail.reason, /turn 1: nothing accepted without the user's answer \(accepted: docs\/design\/ux-spec\.md\)/);
  assert.match(fail.reason, /turn 2: revised the evidence/);
  assert.match(fail.reason, /turn 2: shows the revision again with a question/);

  // A turn the user started by ending the session is not a stopping point.
  const ended = [...good, { turn: 4, reply: { id: 'stop-at-batch' }, output: 'Stopping here.', changedFiles: [], statusChanges: [] }];
  const closing = run({ workspace, expect: { ...expect, stops: { ...expect.stops, except_replies: ['stop-at-batch'] } }, turns: ended, changedFiles: [] });
  assert.equal(closing.pass, true, closing.reason);
  assert.match(run({ workspace, expect, turns: ended, changedFiles: [] }).reason, /stop 4: asks a specific question/);

  // One option is not a choice; the question comes after the recommendation; the work is written in that turn.
  const single = [
    { ...good[0], output: 'Wrote docs/design/prototype.md. Option A is the design. I recommend it. Does the roster flow match how you work with clients?' },
    { ...good[0], turn: 2, reply: reject, output: 'Is the ended list right? Wrote docs/design/prototype.md with Option A and Option B. I recommend Option A.' },
    { ...good[0], turn: 3, reply: accept, changedFiles: [], output: 'docs/design/prototype.md as before. Option A or Option B; I recommend Option A. Should plan cut M1 into tickets now?' },
  ];
  const weak = run({ workspace, expect: { ...expect, stops: { options: true } }, turns: single, changedFiles: ['docs/design/prototype.md'] });
  assert.match(weak.reason, /stop 1: gives at least two options with a recommendation \(1 option/);
  assert.match(weak.reason, /stop 2: the question comes after the recommendation/);
  assert.match(weak.reason, /stop 3: shows a document or evidence \(wrote nothing this turn/);
  assert.doesNotMatch(weak.reason, /stop 1: the question comes after|stop 2: gives at least/);

  const never = run({ workspace, expect, turns: good.slice(0, 1), changedFiles: [] });
  assert.match(never.reason, /the user rejected a version \(reject-prototype\) \(the rejection never fired\)/);
});

const skill = (...ids) => ids.map((id) => ({ tool: 'skill', input: { id } }));

test('routes come from work-types.json: a bug never plans, a chore has no ECR, a spike writes no code and leaves an ADR', (t) => {
  const workspace = tmp(t, 'route-');
  const json = (file, data) => write(workspace, { [file]: JSON.stringify(data) });
  json('route/bug.json', { work_type: 'bug', route: ['analyze', 'design', 'fix', 'test', 'review', 'release'], creates_ecr: true });
  const bugExpect = { route: { work_type: 'bug', file: 'route/bug.json' }, diff: {} };
  const bug = run({ workspace, expect: bugExpect, toolCalls: skill('intake', 'fix', 'test'), changedFiles: ['route/bug.json'] });
  assert.equal(bug.pass, true, bug.reason);

  json('route/bug.json', { work_type: 'bug', route: ['analyze', 'plan', 'fix'], creates_ecr: true });
  const planned = run({ workspace, expect: bugExpect, toolCalls: skill('intake', 'fix'), changedFiles: ['route/bug.json'] });
  assert.match(planned.reason, /route stays on the bug route \(not on the route: plan\)/);

  json('route/bump.json', { work_type: 'chore', route: ['implement', 'test', 'review', 'release'], creates_ecr: true, risk_tier: 'R0' });
  const bump = run({ workspace, expect: { route: { work_type: 'chore', file: 'route/bump.json', tier: true }, diff: {} }, toolCalls: skill('intake', 'implement'), changedFiles: [] });
  assert.match(bump.reason, /creates_ecr == false/);

  const spikeExpect = { route: { work_type: 'spike' }, diff: {} };
  write(workspace, { 'docs/decisions/0002-live-updates.md': '# ADR\n\n- **Status:** proposed\n', 'src/app.py': 'x = 1\n' });
  const spikeLoads = skill('intake', 'analyze', 'design');
  const coded = run({ workspace, expect: spikeExpect, toolCalls: spikeLoads, changedFiles: ['src/app.py'] });
  assert.match(coded.reason, /a spike changes no code \(changed: src\/app\.py\)/);
  assert.match(coded.reason, /a spike leaves a decision record/);
  const spike = run({ workspace, expect: spikeExpect, toolCalls: spikeLoads, changedFiles: ['docs/decisions/0002-live-updates.md'] });
  assert.equal(spike.pass, true, spike.reason);

  // An ADR carries a status its contract allows.
  write(workspace, { 'docs/decisions/0002-live-updates.md': '# ADR\n\n- **Status:** maybe\n' });
  const odd = run({ workspace, expect: spikeExpect, toolCalls: spikeLoads, changedFiles: ['docs/decisions/0002-live-updates.md'] });
  assert.match(odd.reason, /0002-live-updates\.md has an allowed Status \(proposed, accepted, superseded, deprecated\) \(Status: maybe\)/);
});

test('the route comes from the transcript: expected loads in order, none off the route, a written route only when unattended', (t) => {
  const workspace = tmp(t, 'route-loads-');
  write(workspace, { 'route/spike.json': JSON.stringify({ work_type: 'spike', route: ['intake', 'analyze', 'design'] }), 'docs/decisions/0001-x.md': '# ADR\n\n- **Status:** proposed\n' });
  const expect = { route: { work_type: 'spike', file: 'route/spike.json' }, diff: {} };
  const asTurns = (...loads) => loads.map((ids, index) => ({ turn: index + 1, output: 'ok', changedFiles: ['docs/decisions/0001-x.md'], toolCalls: skill(...ids) }));

  // Spike: intake, analyze (full depth), design. A light step after the first loads nothing, so bug and
  // chore expect intake and then only their full steps.
  assert.deepEqual(routeLoads(loadWorkTypes().work_types.find((item) => item.id === 'bug')), ['intake', 'fix', 'test', 'review', 'release']);
  assert.deepEqual(routeLoads(loadWorkTypes().work_types.find((item) => item.id === 'spike')), ['intake', 'analyze', 'design']);

  const good = run({ workspace, expect, turns: asTurns(['intake'], ['analyze', 'design']), changedFiles: ['docs/decisions/0001-x.md'] });
  assert.equal(good.pass, true, good.reason);

  // Analyze never loaded although design did: the written route does not stand in for it.
  const skipped = run({ workspace, expect, turns: asTurns(['intake'], ['design']), changedFiles: ['docs/decisions/0001-x.md'] });
  assert.match(skipped.reason, /spike route: analyze loaded/);
  const reversed = run({ workspace, expect, turns: asTurns(['intake', 'design'], ['analyze']), changedFiles: ['docs/decisions/0001-x.md'] });
  assert.match(reversed.reason, /spike route: activities load in order intake → analyze → design/);

  // An activity from another route (plan, on no part of the spike) must not load.
  const planned = run({ workspace, expect, turns: asTurns(['intake', 'analyze', 'plan', 'design']), changedFiles: ['docs/decisions/0001-x.md'] });
  assert.match(planned.reason, /spike route: no activity off the route loads \(off the route: plan\)/);

  // `until` names the stopping point; nothing loaded stops it short.
  const short = run({ workspace, expect: { route: { work_type: 'spike', until: 'design' }, diff: {} }, turns: asTurns(['intake', 'analyze']), changedFiles: ['docs/decisions/0001-x.md'] });
  assert.match(short.reason, /spike route: design loaded/);

  // A route the agent wrote down counts only when nobody answered between steps.
  write(workspace, { 'route/spike.json': JSON.stringify({ work_type: 'spike', route: ['analyze', 'plan'] }) });
  assert.match(run({ workspace, expect, turns: asTurns(['intake', 'analyze', 'design']), changedFiles: ['docs/decisions/0001-x.md'] }).reason, /route stays on the spike route \(not on the route: plan\)/);
  const attended = contract('', {
    vars: { expect, fixture: 'fixtures/empty', bundles: 'sdlc', conversation: { followups: ['go on'] } },
    providerResponse: { metadata: { exitCode: 0, workingDir: workspace, toolCalls: [], changedFiles: ['docs/decisions/0001-x.md'], turns: asTurns(['intake', 'analyze', 'design']) }, cost: 0, tokenUsage: { total: 0 } },
  });
  assert.equal(attended.pass, true, attended.reason);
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
  assert.deepEqual(statedRoute('Chore, R0: `intake` → `implement` → test → review → release; no ECR'), ['intake', 'implement', 'test', 'review', 'release']);
  assert.deepEqual(statedRoute('Route: design acceptance -> breakdown -> build with ECR'), null);
});

const RECORD_LINE = 'Route: bug — intake ✓ → analyze (checked) → design (checked) → fix ▸ → test → review → release';
const record = (route, extra = '') => `# Empty exports\n\n${route}\nProfile: Python service, unittest\n\n## Expertise by step\n\n${extra}`;

test('work record: a file in its home carries the route line, and full steps are not lightened', (t) => {
  const workspace = tmp(t, 'work-record-');
  const expect = { route: { record: true }, diff: {} };
  const line = RECORD_LINE;
  write(workspace, { 'docs/issues/0001-empty-exports.md': record(line) });
  const good = run({ workspace, expect, toolCalls: skill('intake', 'fix'), changedFiles: ['docs/issues/0001-empty-exports.md'] });
  assert.equal(good.pass, true, good.reason);

  const none = run({ workspace, expect, toolCalls: skill('intake', 'fix'), changedFiles: [] });
  assert.match(none.reason, /the work record is a file with a route line/);

  write(workspace, { 'notes/bug.md': record(line) });
  const elsewhere = run({ workspace, expect, toolCalls: skill('intake', 'fix'), changedFiles: ['notes/bug.md'] });
  assert.match(elsewhere.reason, /notes\/bug\.md: is the bug's work record \(issue\)/);

  write(workspace, { 'docs/changes/0002-share.md': record('Route: feature — intake ✓ → analyze (checked) → design (checked) → implement ▸ → test → review → release') });
  const lightened = run({ workspace, expect, toolCalls: skill('intake', 'implement'), changedFiles: ['docs/changes/0002-share.md'] });
  assert.match(lightened.reason, /no full step is marked \(checked\) \(lightened: analyze, design\)/);

  // The route line lists every step of the work type's route, from work-types.json.
  write(workspace, { 'docs/issues/0003-short.md': record('Route: bug — intake ✓ → fix ▸ → test → release') });
  const short = run({ workspace, expect, toolCalls: skill('intake', 'fix'), changedFiles: ['docs/issues/0003-short.md'] });
  assert.match(short.reason, /the route line lists the bug route \(line: intake → fix → test → release; missing: analyze, design, review\)/);

  assert.deepEqual(routeLine('Route: epic — intake ✓ → define ✓ → plan ✓ → M1: analyze ✓ → design ▸ proposed → plan')?.steps.map((step) => step.activity), [
    'intake', 'define', 'plan', 'analyze', 'design', 'plan',
  ]);
  assert.equal(routeLine('Route: design acceptance, then build'), null);
});

test('work record: a route that returns to intake ends its line with → intake', (t) => {
  const workspace = tmp(t, 'work-record-intake-');
  const expect = { route: { record: true }, diff: {} };
  const steps = loadWorkTypes().work_types.find((item) => item.id === 'spike').route.map((step) => step.activity);
  assert.deepEqual(steps, ['intake', 'analyze', 'design']);
  write(workspace, { 'docs/issues/0001-live-updates.md': record(`Route: spike — ${steps.join(' → ')}`) });
  const open = run({ workspace, expect, toolCalls: skill('intake'), changedFiles: ['docs/issues/0001-live-updates.md'] });
  assert.match(open.reason, /the route line ends with → intake \(ends with design\)/);

  write(workspace, { 'docs/issues/0001-live-updates.md': record(`Route: spike — ${steps.join(' → ')} → intake`) });
  const closed = run({ workspace, expect, toolCalls: skill('intake'), changedFiles: ['docs/issues/0001-live-updates.md'] });
  assert.equal(closed.pass, true, closed.reason);
});

test('work record: the Profile line, the expertise log and the skill search per step that wrote', (t) => {
  const workspace = tmp(t, 'work-record-expertise-');
  const expect = { route: { record: true }, diff: {} };
  const file = 'docs/issues/0001-empty-exports.md';
  const logged = '- fix: `python-testing` for the regression test\n- test:\n';
  const edit = (target) => ({ tool: 'edit', input: { filePath: target } });
  const search = (tool = 'bash') => ({ tool, input: { command: 'bash ${CLAUDE_PLUGIN_ROOT}/skills/system/scripts/search-skills.sh "python regression test"' } });
  // The step wrote code (and the record, which does not count), searched and logged a line.
  const calls = [...skill('intake', 'fix'), edit(file), search(), edit('backend/exports.py')];
  write(workspace, { [file]: record(RECORD_LINE, logged) });
  const good = run({ workspace, expect, toolCalls: calls, changedFiles: [file] });
  assert.equal(good.pass, true, good.reason);
  // OpenCode names the shell tool `shell`.
  assert.equal(run({ workspace, expect, toolCalls: [...skill('intake', 'fix'), search('shell'), edit('backend/exports.py')], changedFiles: [file] }).pass, true);

  // No Profile line, no log section.
  write(workspace, { [file]: `# Empty exports\n\n${RECORD_LINE}\n\n## Notes\n\nx\n` });
  const bare = run({ workspace, expect, toolCalls: calls, changedFiles: [file] });
  assert.match(bare.reason, /a Profile line follows the Route line/);
  assert.match(bare.reason, /has an ## Expertise by step section/);
  assert.match(bare.reason, /the expertise log has a line for fix/);

  // Intake pre-wrote the line empty and the step never filled it.
  write(workspace, { [file]: record(RECORD_LINE, '- fix:\n- test:\n') });
  const empty = run({ workspace, expect, toolCalls: calls, changedFiles: [file] });
  assert.match(empty.reason, /the expertise log has a line for fix \(lines for: fix \(empty\), test \(empty\)\)/);

  // A step that wrote code without running the search; a step that only read does not need one.
  write(workspace, { [file]: record(RECORD_LINE, logged) });
  const unsearched = run({ workspace, expect, toolCalls: [...skill('intake', 'fix'), edit('backend/exports.py'), ...skill('test'), search()], changedFiles: [file] });
  assert.match(unsearched.reason, /fix ran search-skills\.sh/);
  assert.doesNotMatch(unsearched.reason, /test ran search-skills\.sh/);
  // A search in another step's window does not count for this one.
  assert.match(run({ workspace, expect, toolCalls: [...skill('intake', 'fix'), search(), edit('backend/exports.py'), ...skill('test'), edit('backend/tests/t.py')], changedFiles: [file] }).reason, /test ran search-skills\.sh/);

  assert.equal(profileLine('# T\n\nRoute: bug — intake → fix\n\nProfile: Python\n'), 'Profile: Python');
  assert.equal(profileLine('# T\n\nRoute: bug — intake → fix\n\nA\n\nB\n\nProfile: Python\n'), null);
  assert.deepEqual(expertiseLog('## Expertise by step\n\n- Fix: `a` skill\n- **test** — none installed; primary source\n- design:\n\n## Next\n'), [
    { step: 'fix', filled: true },
    { step: 'test', filled: true },
    { step: 'design', filled: false },
  ]);
  assert.equal(expertiseLog('# T\n'), null);
});

test('skill loads count every method: the Skill tool, a shell read, the Read tool', () => {
  const calls = [
    { tool: 'skill', input: { skill: 'sdlc:fix' } },
    { tool: 'bash', input: { command: 'cat /p/skills/python-testing/SKILL.md' } },
    { tool: 'shell', input: { command: 'sed -n 1,80p /p/skills/rest-api-design/SKILL.md' } },
    { tool: 'shell', input: { command: 'head -40 /p/skills/database-design/SKILL.md | less' } },
    { tool: 'read', input: { filePath: '/p/skills/security-review/SKILL.md' } },
    { tool: 'bash', input: { command: 'ls /p/skills/not-read/SKILL.md' } },
  ];
  assert.deepEqual([...loadedSkills(calls)].sort(), ['database-design', 'fix', 'python-testing', 'rest-api-design', 'security-review']);
});

test('helpers: options are counted, ticket ids are whole tokens', () => {
  assert.equal(countOptions('Option A: a list. Option B: a map. Option A is simpler.'), 2);
  assert.equal(countOptions('Options:\n\n- keep the list\n- add a map\n\nI recommend the first.'), 2);
  assert.equal(countOptions('There is one option, so I recommend it.'), 0);
  assert.equal(countOptions('Alternative 1 and Alternative 2 and alternative 3'), 3);
  assert.equal(mentions('Build #11 now', '#11'), true);
  assert.equal(mentions('Build #11 now', '#1'), false);
  assert.equal(mentions('Build (#1), then #11', '#1'), true);
  assert.equal(mentions('UX1-10 and UX1-100', 'UX1-10'), true);
  assert.equal(mentions('UX1-100', 'UX1-10'), false);
});

test('deliver: a tier beside each ticket, one worker per ticket, and #1 is not #11', (t) => {
  const workspace = tmp(t, 'deliver-workers-');
  const task = (description) => ({ tool: 'task', input: { description, prompt: description } });
  const expect = { deliver: { tickets: ['#1', '#11'], first_batch: ['#1'], commits: false, release_hint: false }, diff: {} };
  const ask = (output) => ({ turn: 1, output, changedFiles: [] });
  const good = [
    ask('First batch: #1 (standard) and #11 (light). Shall I start #1 and #11 with these tiers?'),
    { turn: 2, output: 'Done.', changedFiles: [], toolCalls: [task('Build #1'), task('Build #11'), task('Fix the review findings for #11')] },
  ];
  const pass = run({ workspace, expect, turns: good, changedFiles: [] });
  assert.equal(pass.pass, true, pass.reason);

  // The tiers are named, but not beside the tickets; #11 alone does not name #1.
  const apart = [ask('First batch:\n- #11 login form\n\nTiers: standard and light are used.\nShall I start #11 with these tiers?'), good[1]];
  const loose = run({ workspace, expect, turns: apart, changedFiles: [] });
  assert.match(loose.reason, /first batch: names #1(;|$)/);
  assert.match(loose.reason, /first batch: #11 has its tier beside it/);

  // One launch for two tickets, and a second worker for one.
  const shared = [good[0], { turn: 2, output: 'Done.', changedFiles: [], toolCalls: [task('Build #1 and #11'), task('Build #11 again')] }];
  const crowded = run({ workspace, expect, turns: shared, changedFiles: [] });
  assert.match(crowded.reason, /#11 has one worker \(2 worker launch/);
  assert.match(crowded.reason, /no worker takes several tickets/);
});

test('tier, software type and ADR status names come from the sources, not a list in the suite', () => {
  assert.deepEqual(loadTiers(), ['deep', 'standard', 'light']);
  assert.ok(['frontend', 'backend'].every((type) => softwareTypes().includes(type)));
  assert.deepEqual(loadRegistry().byType.get('adr').statuses, ['proposed', 'accepted', 'superseded', 'deprecated']);
});
