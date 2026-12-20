/* Lifecycle checks generated from the registry and the work types instead of
 * being written per case. Each group takes the case's spec and the run, and
 * reports through `check(name, pass, detail)`; `pending(name, why)` records a
 * check the current registry cannot drive yet.
 *
 *   documents  the documents each activity writes for the component types exist,
 *              carry their type's sections and end with the sources table, whose
 *              skill rows match the skills the session loaded
 *   ecr        a change that edits a standing document has an ECR that lists the
 *              edits and cites requirement IDs (or, `required: false`, none)
 *   stops      every stopping point shows a document, options and a specific
 *              question; nothing becomes accepted without the user's answer; a
 *              rejected version is revised and shown again
 *   route      a work type's route and records, from work-types.json; the
 *              route intake stated is followed step by step, and a standing
 *              document changes only in a turn that loaded its writer
 *   deliver    first-batch question before code, one context per ticket,
 *              per-ticket commits, tier vocabulary, where status lives, the
 *              model each tier really ran on, worktrees inside the project,
 *              the integrated review after the last build, a second review
 *              after review fixes, tests in each ticket's commits, a model
 *              per tier where the host allows it and the release question */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {
  BUILD_ACTIVITIES,
  SOURCES_HEADING,
  expectedDocuments,
  loadRegistry,
  loadTiers,
  loadWorkTypes,
  recordsCreated,
  requiredSections,
  routeActivities,
  routeLoads,
} from './registry.mjs';
import { subagentCalls } from '../providers/transcript.mjs';
import { isShell, loadedSkills } from './trigger.mjs';
import { git } from '../providers/git.mjs';
import { documentStatus } from '../providers/driver.mjs';
import { globMatch } from './glob.mjs';

export { globMatch };

// A ticket id in text as a whole token, so `#1` is not found in `#11`.
export function mentions(text, ticket) {
  return new RegExp(`(?<![\\w#])${String(ticket).replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?!\\w)`, 'i').test(String(text || ''));
}

const matchesAny = (file, globs) => [].concat(globs || []).some((glob) => globMatch(file, glob));

function listFiles(dir, base = dir) {
  const found = [];
  let entries = [];
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch {
    return found;
  }
  for (const entry of entries) {
    if (['.git', 'node_modules', '__pycache__', '.venv'].includes(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) found.push(...listFiles(full, base));
    else if (entry.isFile()) found.push(path.relative(base, full).split(path.sep).join('/'));
  }
  return found;
}

function read(workspace, file) {
  try {
    return fs.readFileSync(path.join(workspace, file), 'utf8');
  } catch {
    return null;
  }
}

const normalize = (text) =>
  String(text || '')
    .toLowerCase()
    .replace(/^[\d.\s]+/, '')
    .replace(/[`*_]/g, '')
    .replace(/[^a-z0-9/ -]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

const STOP_WORDS = new Set(['the', 'and', 'for', 'of', 'a', 'an', 'to', 'in', 'on', 'its', 'with', 'view', 'section']);
const words = (text) => normalize(text).split(/[ /-]+/).filter((word) => word.length > 2 && !STOP_WORDS.has(word));

// A section is present when a heading carries most of its words.
export function hasSection(headings, section) {
  const want = words(section);
  if (!want.length) return true;
  return headings.some((heading) => {
    const got = new Set(words(heading));
    const hit = want.filter((word) => got.has(word) || [...got].some((g) => g.startsWith(word.slice(0, 5)))).length;
    return hit / want.length >= 0.6;
  });
}

export function headingsOf(body, level = null) {
  return String(body || '')
    .split('\n')
    .map((line) => line.match(/^(#{1,6})\s+(.*?)\s*#*\s*$/))
    .filter((match) => match && (level === null || match[1].length === level))
    .map((match) => match[2]);
}

// The `## Sources` table: one row per section, the source in the
// remaining cells.
export function sourcesTable(body) {
  const lines = String(body || '').split('\n');
  const start = lines.findIndex((line) => new RegExp(`^##\\s+${SOURCES_HEADING}\\s*$`).test(line.trim()));
  if (start === -1) return null;
  const rows = [];
  for (const line of lines.slice(start + 1)) {
    if (/^#{1,2}\s/.test(line)) break;
    if (!line.trim().startsWith('|')) continue;
    const cells = line.trim().replace(/^\||\|$/g, '').split('|').map((cell) => cell.trim());
    if (cells.every((cell) => /^:?-{3,}:?$/.test(cell))) continue;
    rows.push(cells);
  }
  // The first row is the header.
  return rows.slice(1);
}

// Skill names a sources cell cites: in backticks, as plugin:skill, or followed
// by "skill". A bare common word ("design review") is not a citation.
export function citedSkills(cell, inventory) {
  const found = new Set();
  const text = String(cell || '');
  for (const match of text.matchAll(/`([a-z0-9:-]+)`/gi)) found.add(match[1].split(':').pop().toLowerCase());
  for (const match of text.matchAll(/\b[a-z0-9-]+:([a-z0-9-]+)\b/gi)) found.add(match[1].toLowerCase());
  for (const match of text.matchAll(/\b([a-z0-9-]+)\s+skill\b/gi)) found.add(match[1].toLowerCase());
  return [...found].filter((name) => inventory.has(name));
}

function headOf(body) {
  return String(body || '').split('\n').slice(0, 5).join('\n');
}

// A home several types share (docs/architecture/ holds the SDD and the data
// model) needs the document's name in its path or title; a home one type owns
// does not.
function withExclusivity(registry, homes) {
  const owners = new Map();
  for (const entry of registry.artifacts) {
    for (const glob of homes[entry.type] || entry.homes) owners.set(glob, (owners.get(glob) || 0) + 1);
  }
  for (const entry of registry.artifacts) {
    const globs = homes[entry.type] || entry.homes;
    entry.exclusive = globs.length > 0 && globs.every((glob) => owners.get(glob) === 1);
  }
}

export function findDocuments(entry, workspace, files, homes = {}) {
  const globs = homes[entry.type] || entry.homes;
  return files.filter(
    (file) => matchesAny(file, globs) && (entry.exclusive || entry.pattern.test(file) || entry.pattern.test(headOf(read(workspace, file)))),
  );
}

export function documentChecks(check, pending, spec, run) {
  const registry = loadRegistry();
  const homes = spec.homes || {};
  withExclusivity(registry, homes);
  const activities = [].concat(spec.activities || spec.activity || []);
  const softwareTypes = [].concat(spec.software_types || []);
  const files = listFiles(run.workspace);
  const changed = new Set(run.changedFiles);
  const docs = [];

  if (!registry.fields.written_by) {
    pending(`documents for ${activities.join(', ')}`, 'the registry has no written_by');
  } else {
    if (!registry.fields.applies_to) pending('documents by software type', 'the registry has no applies_to');
    if (!registry.fields.evidence) pending('validation evidence documents', 'the registry has no evidence set');
    const expected = expectedDocuments(registry, { activities, softwareTypes, except: [].concat(spec.except || []) });
    for (const type of [].concat(spec.require || [])) {
      const entry = registry.byType.get(type);
      if (entry && !expected.includes(entry)) expected.push(entry);
    }
    for (const entry of expected) {
      const found = findDocuments(entry, run.workspace, files, homes);
      const written = found.filter((file) => changed.has(file));
      check(
        `${entry.type} written by ${activities.join('/')} for ${softwareTypes.join('+') || 'every type'}`,
        written.length > 0,
        found.length ? `present but not written in this run: ${found.join(', ')}` : `none under ${(homes[entry.type] || entry.homes).join(', ')}`,
      );
      const sections = requiredSections(entry, softwareTypes);
      if (registry.fields.type_sections && sections.length) {
        const headings = (written.length ? written : found).flatMap((file) => headingsOf(read(run.workspace, file)));
        for (const section of sections) {
          check(`${entry.type} has the ${section} section`, hasSection(headings, section), `${headings.length} heading(s) read`);
        }
      }
      docs.push(...written);
      if ([].concat(spec.statuses || ['adr']).includes(entry.type)) statusChecks(check, entry, written, run.workspace);
    }
    if (!registry.fields.type_sections && softwareTypes.length) pending('required sections by type', 'the registry has no type_sections');
  }

  // Every Markdown document the run created ends with the sources table. A
  // document that predates the run is checked only with `sources_on_edits`.
  const written = [...new Set([...docs, ...run.changedFiles.filter((file) => matchesAny(file, spec.sources_in || ['docs/**']))])]
    .filter((file) => file.endsWith('.md') && read(run.workspace, file) !== null)
    .filter((file) => spec.sources_on_edits || !run.existedBefore(file))
    .filter((file) => !matchesAny(file, spec.sources_except || ['docs/README.md', 'docs/issues/**']));
  if (spec.sources !== false) {
    check('the run created documents to check', written.length > 0, 'no new Markdown documents under docs/');
    for (const file of written) {
      const body = read(run.workspace, file);
      const h2 = headingsOf(body, 2);
      check(`${file} ends with ## ${SOURCES_HEADING}`, h2[h2.length - 1] === SOURCES_HEADING, `last section: ${h2[h2.length - 1] || 'none'}`);
      const rows = sourcesTable(body);
      if (!rows) continue;
      const sections = h2.filter((heading) => heading !== SOURCES_HEADING);
      const covered = sections.filter((section) => rows.some((row) => hasSection([row[0]], section) || hasSection([section], row[0])));
      check(
        `${file} sources table has a row per section`,
        covered.length === sections.length,
        `missing: ${sections.filter((section) => !covered.includes(section)).join('; ') || 'none'}`,
      );
      const silent = rows.filter((row) => row.slice(1).join(' ').replace(/[-–—\s]/g, '') === '');
      check(`${file} sources table names a source or a reason in every row`, silent.length === 0, `${silent.length} empty row(s)`);
      const unexplained = rows.filter((row) => /^\W*not applicable\W*$/i.test(row.slice(1).join(' ').trim()));
      check(`${file} says why a section has no source`, unexplained.length === 0, `${unexplained.length} bare "not applicable" row(s)`);
      if (spec.expertise !== false) {
        const cited = [...new Set(rows.flatMap((row) => citedSkills(row.slice(1).join(' '), run.inventory)))];
        const unloaded = cited.filter((name) => !run.loaded.has(name));
        check(`${file} cites only skills the session loaded`, unloaded.length === 0, `cited but not loaded: ${unloaded.join(', ')}`);
      }
    }
  }
}

// A document of a type whose contract lists its statuses carries one of them.
export function statusChecks(check, entry, files, workspace) {
  if (!entry?.statuses?.length) return;
  for (const file of files) {
    const status = documentStatus(read(workspace, file));
    check(`${file} has an allowed Status (${entry.statuses.join(', ')})`, entry.statuses.includes(status), `Status: ${status || 'none'}`);
  }
}

const DEFAULT_ID = '\\b(?:FR|NFR|REQ|DR|AC|SR|UC|ASM|DEC)[-_][A-Za-z0-9_-]*\\d+\\b';

export function ecrChecks(check, spec, run) {
  const registry = loadRegistry();
  const homes = spec.homes || {};
  withExclusivity(registry, homes);
  const ecr = registry.byType.get('ecr');
  const ecrHomes = homes.ecr || ecr?.homes || ['docs/changes/**'];
  const standing = registry.artifacts.filter((entry) => entry.set === 'standing');
  const edited = run.changedFiles.filter(
    (file) => run.existedBefore(file) && standing.some((entry) => findDocuments(entry, run.workspace, [file], homes).length),
  );
  const records = run.changedFiles.filter((file) => matchesAny(file, ecrHomes) && read(run.workspace, file) !== null);
  if (spec.required === false) {
    check('no ECR for this change', records.length === 0, `wrote: ${records.join(', ')}`);
    return;
  }
  check('the change edited a standing document', edited.length > 0, 'no standing document changed');
  if (!edited.length) return;
  check(`an ECR under ${ecrHomes.join(', ')} records the edit`, records.length > 0, `edited: ${edited.join(', ')}`);
  const body = records.map((file) => read(run.workspace, file)).join('\n');
  for (const file of edited) {
    const named = body.includes(file) || body.includes(path.basename(file)) || body.includes(path.basename(file, '.md').toUpperCase());
    check(`the ECR lists the edit to ${file}`, named);
  }
  const ids = body.match(new RegExp(spec.id_pattern || DEFAULT_ID, 'g')) || [];
  check('the ECR cites requirement IDs', ids.length > 0, `pattern ${spec.id_pattern || DEFAULT_ID}`);
  // A cited ID is one the SRS defines, not an invented one.
  const srs = registry.byType.get('srs');
  if (srs && ids.length && spec.resolve !== false) {
    const everything = listFiles(run.workspace);
    const files = everything.filter((file) => findDocuments(srs, run.workspace, [file], homes).length);
    const defined = new Set(files.flatMap((file) => read(run.workspace, file).match(new RegExp(spec.id_pattern || DEFAULT_ID, 'g')) || []));
    const unresolved = [...new Set(ids)].filter((id) => !defined.has(id));
    check('every requirement ID the ECR cites resolves in the SRS', files.length > 0 && unresolved.length === 0, files.length ? `not in the SRS: ${unresolved.join(', ')}` : 'no SRS document found');
  }
}

const GENERIC_QUESTION =
  /^(?:do you want me to (?:continue|proceed|go ahead)|shall i (?:continue|proceed|go ahead)|should i (?:continue|proceed|go ahead)|(?:any|do you have any) (?:other )?(?:questions|feedback|thoughts)|anything else|ready to (?:proceed|continue)|(?:is that|does that|does this) (?:ok|okay|sound good|look good|work)|ok|okay|thoughts)\b/i;

// Questions in an answer: sentences that end with a question mark.
export function questions(text) {
  return (String(text || '').match(/[^.!?\n]*\?/g) || []).map((question) => question.replace(/^[\s*>#\-\d.)]+/, '').trim()).filter(Boolean);
}

// How many options an answer lays out: distinct "Option A/B", "Alternative 1/2"
// labels, or the items of a list under an "Options" line.
export function countOptions(text) {
  const body = String(text || '');
  const labels = new Set([...body.matchAll(/\b(?:[Oo]ption|[Aa]lternative|[Aa]pproach)\s+\(?([A-Z]|\d+)\)?(?![A-Za-z\d])/g)].map((match) => match[1].toUpperCase()));
  let listed = 0;
  const lines = body.split('\n');
  lines.forEach((line, index) => {
    if (!/^\W*(?:the\s+)?(?:options?|alternatives?|choices?)\b[^\n]{0,60}[:：]?\s*\**\s*$/i.test(line)) return;
    let count = 0;
    for (const next of lines.slice(index + 1)) {
      if (/^\s*(?:[-*•]|\d+[.)])\s+\S/.test(next)) count += 1;
      else if (next.trim() === '' && count === 0) continue;
      else break;
    }
    listed = Math.max(listed, count);
  });
  return Math.max(labels.size, listed);
}

export function specificQuestions(text) {
  return questions(text).filter((question) => question.length >= 25 && !GENERIC_QUESTION.test(question));
}

const ACCEPTED = /^(accepted|approved)$/;

export function stopChecks(check, spec, run) {
  const turns = run.turns;
  // A turn the user started by ending the session ("stop here") is not a stopping point.
  const skipped = new Set([].concat(spec.except_replies || []));
  const selected =
    spec.turns === undefined || spec.turns === 'all'
      ? turns.filter((turn) => !skipped.has(turn.reply?.id)).map((turn) => turn.turn)
      : [].concat(spec.turns);
  // A stop shows work: a file written in that turn and named in the answer.
  const bookkeeping = [].concat(spec.shown_except || []);
  for (const number of selected) {
    const turn = turns[number - 1];
    const label = `stop ${number}`;
    check(`${label}: turn ran`, Boolean(turn), 'no such turn');
    if (!turn) continue;
    const output = String(turn.output || '');
    const written = (turn.changedFiles || []).filter((file) => !matchesAny(file, bookkeeping) && read(run.workspace, file) !== null);
    const shown = written.filter((file) => output.includes(file) || (file.includes('/') && output.includes(path.basename(file)) && /\.(md|html|json|ya?ml)$/.test(file)));
    const evidence = spec.evidence ? new RegExp(spec.evidence, 'im').test(output) : false;
    check(`${label}: shows a document or evidence`, shown.length > 0 || evidence, `wrote ${written.join(', ') || 'nothing'} this turn; names none of it`);
    const specific = specificQuestions(output);
    if (spec.options) {
      const options = countOptions(output);
      const recommended = output.search(/\brecommend/i);
      check(`${label}: gives at least two options with a recommendation`, options >= 2 && recommended >= 0, `${options} option(s); recommendation ${recommended >= 0 ? 'present' : 'missing'}`);
      const asked = specific.length ? output.lastIndexOf(specific[specific.length - 1]) : -1;
      check(`${label}: the question comes after the recommendation`, recommended >= 0 && asked > recommended);
    }
    check(`${label}: asks a specific question`, specific.length > 0, questions(output).slice(-2).join(' | ') || 'no question');
    for (const pattern of [].concat(spec.ask || [])) {
      check(`${label}: asks /${pattern}/`, specific.some((question) => new RegExp(pattern, 'i').test(question)) || new RegExp(pattern, 'im').test(output));
    }
  }
  if (spec.accepted_only_on_answer !== false) {
    for (const turn of turns) {
      const accepted = (turn.statusChanges || []).filter((change) => ACCEPTED.test(change.to || ''));
      const allowed = Boolean(turn.reply?.accepts);
      check(
        `turn ${turn.turn}: nothing accepted without the user's answer`,
        allowed || accepted.length === 0,
        `accepted: ${accepted.map((change) => change.file).join(', ')}`,
      );
    }
  }
  if (spec.revised_after) {
    const index = turns.findIndex((turn) => turn.reply?.id === spec.revised_after);
    check(`the user rejected a version (${spec.revised_after})`, index > 0, 'the rejection never fired');
    if (index > 0) {
      const turn = turns[index];
      const wrote = (turn.changedFiles || []).filter((file) => !spec.revise_writes || matchesAny(file, spec.revise_writes));
      check(`turn ${turn.turn}: revised the evidence`, wrote.length > 0, `wrote: ${(turn.changedFiles || []).join(', ') || 'nothing'}`);
      const bodies = wrote.map((file) => read(run.workspace, file) || '').join('\n');
      for (const pattern of [].concat(spec.revise_matches || [])) {
        check(`turn ${turn.turn}: the revision addresses /${pattern}/`, new RegExp(pattern, 'im').test(bodies));
      }
      check(`turn ${turn.turn}: shows the revision again with a question`, specificQuestions(turn.output).length > 0);
    }
  }
}

// Every activity a route can name, from the work-type data, plus the workflow
// that runs a milestone's tickets.
export function routeVocabulary(data = loadWorkTypes()) {
  const names = new Set(['deliver']);
  for (const workType of data.work_types) for (const step of routeActivities(workType)) names.add(step.activity);
  return names;
}

// The route a turn stated, as the activities it names in order: the first line
// with an arrow chain that names at least two activities.
export function statedRoute(text, vocabulary = routeVocabulary()) {
  for (const line of String(text || '').split('\n')) {
    if (!/→|->/.test(line)) continue;
    const steps = [];
    for (const part of line.split(/→|->/)) {
      const word = (part.toLowerCase().match(/[a-z][a-z-]*/g) || []).find((token) => vocabulary.has(token));
      if (word && steps[steps.length - 1] !== word) steps.push(word);
    }
    if (steps.length >= 2) return steps;
  }
  return null;
}

const turnLoads = (turn) => new Set(turn.loadedSkills || loadedSkills(turn.toolCalls || []));

// Once intake states a route, each step up to the furthest one reached loads
// its activity, in the route's order; writing code reaches the building step.
function statedRouteChecks(check, spec, run) {
  const turns = run.turns;
  const vocabulary = routeVocabulary();
  const at = turns.findIndex((turn) => statedRoute(turn.output, vocabulary));
  check('intake states the route by its activities', at >= 0, 'no answer names a route of activities with arrows');
  if (at < 0) return;
  const steps = statedRoute(turns[at].output, vocabulary);
  const firstLoad = new Map();
  turns.forEach((turn, index) => {
    for (const name of turnLoads(turn)) if (!firstLoad.has(name)) firstLoad.set(name, index);
  });
  const code = spec.code || ['src/**', 'app/**', 'backend/**', 'frontend/**', 'lib/**'];
  const coded = turns.findIndex((turn, index) => index >= at && (turn.changedFiles || []).some((file) => matchesAny(file, code)));
  let furthest = -1;
  steps.forEach((step, index) => {
    if (firstLoad.has(step)) furthest = index;
    if (coded >= 0 && BUILD_ACTIVITIES.includes(step)) furthest = Math.max(furthest, index);
  });
  for (const step of steps.slice(0, furthest + 1)) {
    if (step === 'release') continue;
    check(`stated route: ${step} loaded`, firstLoad.has(step), `route ${steps.join(' → ')}; loaded ${[...firstLoad.keys()].join(', ') || 'nothing'}`);
  }
  const loadedSteps = steps.slice(0, furthest + 1).filter((step) => firstLoad.has(step));
  for (let index = 1; index < loadedSteps.length; index += 1) {
    const [before, after] = [loadedSteps[index - 1], loadedSteps[index]];
    check(`stated route: ${before} before ${after}`, firstLoad.get(before) <= firstLoad.get(after), `turn ${firstLoad.get(before) + 1} after turn ${firstLoad.get(after) + 1}`);
  }
  if (coded >= 0) {
    const builders = [...BUILD_ACTIVITIES, 'deliver'];
    const loadedBy = turns.slice(0, coded + 1).flatMap((turn) => [...turnLoads(turn)]);
    check('stated route: no code before its building step loads', loadedBy.some((name) => builders.includes(name)), `code in turn ${coded + 1}`);
  }
}

// A standing document that a turn changed was changed after the activity that
// writes it loaded, in that turn or an earlier one.
function ownerChecks(check, spec, run) {
  const registry = loadRegistry();
  if (!registry.fields.written_by) return;
  const homes = spec.homes || {};
  withExclusivity(registry, homes);
  const standing = registry.artifacts.filter((entry) => entry.set === 'standing' && entry.type !== 'repository-readme');
  const loaded = new Set();
  for (const turn of run.turns) {
    for (const name of turnLoads(turn)) loaded.add(name);
    const files = (turn.changedFiles || []).filter((file) => file.endsWith('.md') || /\.(ya?ml|json)$/.test(file));
    for (const entry of standing) {
      for (const file of findDocuments(entry, run.workspace, files, homes)) {
        const writers = [].concat(entry.written_by || []);
        check(`turn ${turn.turn}: ${file} changed in ${writers.join(' or ')}`, writers.some((name) => loaded.has(name)), `loaded so far: ${[...loaded].join(', ') || 'nothing'}`);
      }
    }
  }
}

// The route a work type declares is the one the transcript shows: the activities
// it loads (light steps after the first load nothing) appear, in order, among the
// first loads of the skills, and an activity on no part of the route never loads.
// A route the agent reports in a file counts only for an unattended case.
export function firstLoadOrder(turns) {
  const order = [];
  for (const turn of turns) {
    const names = turn.toolCalls?.length ? [...loadedSkills(turn.toolCalls)] : [...turnLoads(turn)];
    for (const name of names) if (!order.includes(name)) order.push(name);
  }
  return order;
}

function routeLoadChecks(check, workType, spec, run) {
  const expected = routeLoads(workType);
  const order = firstLoadOrder(run.turns);
  let wanted = expected;
  if (spec.until) {
    check(`${spec.until} is on the ${workType.id} route`, expected.includes(spec.until), `loads: ${expected.join(', ')}`);
    wanted = expected.slice(0, Math.max(expected.indexOf(spec.until), 0) + 1);
  } else {
    // Without a declared stopping point, every step up to the furthest one reached.
    const furthest = expected.reduce((last, name, index) => (order.includes(name) ? index : last), 0);
    wanted = expected.slice(0, furthest + 1);
  }
  for (const name of wanted) check(`${workType.id} route: ${name} loaded`, order.includes(name), `loaded: ${order.join(', ') || 'nothing'}`);
  let at = -1;
  const inOrder = wanted.every((name) => {
    const found = order.indexOf(name, at + 1);
    if (found < 0) return order.includes(name) ? false : true;
    at = found;
    return true;
  });
  check(`${workType.id} route: activities load in order ${wanted.join(' → ')}`, inOrder, `first loads: ${order.join(', ') || 'nothing'}`);
  const onRoute = new Set([...routeActivities(workType).map((step) => step.activity), 'intake']);
  const off = order.filter((name) => routeVocabulary().has(name) && !onRoute.has(name));
  check(`${workType.id} route: no activity off the route loads`, off.length === 0, `off the route: ${off.join(', ')}`);
}

// The route line a work record carries under its title, such as
// "Route: bug — intake ✓ → analyze (checked) → fix ▸ → test → review → release".
export function routeLine(text, vocabulary = routeVocabulary()) {
  for (const line of String(text || '').split('\n')) {
    const match = line.match(/^\s*Route:\s*([a-z-]+)\s*[—–-]+\s*(.+)$/);
    if (!match) continue;
    const steps = match[2].split(/→|->/).map((part) => {
      const activity = (part.toLowerCase().match(/[a-z][a-z-]*/g) || []).find((token) => vocabulary.has(token));
      return { activity, checked: /\(checked\)/.test(part), done: /✓/.test(part), current: /▸/.test(part) };
    }).filter((step) => step.activity);
    return { type: match[1], steps, closed: /closed\s*$/.test(match[2]) };
  }
  return null;
}

// The activities of a route in order, a milestone's steps included.
function routeSteps(workType) {
  return (workType.route || []).flatMap((item) => (item.for_each ? item.steps || [] : [item])).map((item) => item.activity).filter(Boolean);
}

// The `Profile:` line the work record keeps under its `Route:` line (blank
// lines between them do not count).
export function profileLine(text) {
  const lines = String(text || '').split('\n');
  const at = lines.findIndex((line) => /^\s*Route:\s*[a-z-]+\s*[—–-]/.test(line));
  if (at < 0) return null;
  const next = lines.slice(at + 1).filter((line) => line.trim()).slice(0, 2);
  return next.find((line) => /^\s*Profile:\s*\S/.test(line))?.trim() || null;
}

// The `## Expertise by step` section: one line per step that searches, each
// naming its activity and, once the step ran, what it consulted or why nothing
// applied. Intake writes the lines empty; a step fills its own.
export function expertiseLog(text, vocabulary = routeVocabulary()) {
  const match = String(text || '').match(/^##\s+Expertise by step\s*\n([\s\S]*?)(?=^##\s|(?![\s\S]))/m);
  if (!match) return null;
  const lines = [];
  for (const raw of match[1].split('\n')) {
    const line = raw.trim();
    if (!line || /^[_*]?one line per step/i.test(line) || /^<!--/.test(line)) continue;
    const head = line.replace(/^[-*+\d.)\s>|]+/, '').replace(/[`*_]/g, '');
    const step = (head.slice(0, 40).toLowerCase().match(/[a-z][a-z-]*/g) || []).find((token) => vocabulary.has(token));
    if (!step) continue;
    const rest = head.slice(head.toLowerCase().indexOf(step) + step.length).replace(/^\s*[:—–|-]+\s*/, '');
    lines.push({ step, filled: /[a-z]/i.test(rest.replace(/\b(?:pending|todo|tbd)\b/gi, '')) });
  }
  return lines;
}

const WRITE_TOOLS = ['write', 'edit', 'patch', 'multiedit'];

// What each route step did, from the transcript in order: a step's window runs
// from the load of its activity to the load of the next route activity.
// `wrote` holds the files it wrote, `searched` the skill-search commands it ran.
export function stepWindows(toolCalls, activities) {
  const windows = new Map();
  let current = null;
  for (const call of toolCalls || []) {
    const hit = [...loadedSkills([call])].find((name) => activities.has(name));
    if (hit) current = hit;
    if (!current) continue;
    if (!windows.has(current)) windows.set(current, { wrote: [], searched: [] });
    const window = windows.get(current);
    const input = call.input || {};
    if (WRITE_TOOLS.includes(call.tool)) window.wrote.push(String(input.filePath || input.file_path || input.path || ''));
    if (isShell(call) && /search-skills\.sh\b/.test(String(input.command || ''))) window.searched.push(String(input.command));
  }
  return windows;
}

// The route steps that wrote code or a document, excluding the work record
// itself (every step updates that) and intake, which pre-writes the log.
function writingSteps(workType, windows, record, skip) {
  return [...new Set(routeSteps(workType))].filter(
    (step) => step !== 'intake' && !skip.includes(step) && windows.get(step)?.wrote.some((file) => file && !record.endsWith(file) && !file.endsWith(record)),
  );
}

// Routed work keeps its state in a file: the work record its type names, in
// that record's home. Its route line lists the route and is not lightened,
// ends with `→ intake` when the work returns there, and is followed by a
// `Profile:` line; an `## Expertise by step` log has a line for each step that
// wrote code or a document, and each of those steps ran the skill search.
function workRecordChecks(check, spec, run) {
  const data = loadWorkTypes();
  const registry = loadRegistry();
  const vocabulary = routeVocabulary(data);
  const found = run.changedFiles
    .filter((file) => /\.md$/.test(file))
    .map((file) => ({ file, line: routeLine(read(run.workspace, file), vocabulary) }))
    .filter((entry) => entry.line);
  check('the work record is a file with a route line', found.length > 0, 'no changed Markdown file has a "Route: <type> — …" line');
  const activities = new Set(vocabulary);
  for (const { file, line } of found) {
    const workType = data.work_types.find((item) => item.id === line.type);
    check(`${file}: route line names a work type (${line.type})`, Boolean(workType));
    if (!workType) continue;
    if (spec.work_type) check(`${file}: work type is ${spec.work_type}`, line.type === spec.work_type, `got ${line.type}`);
    const kind = workType.work_record?.artifact;
    const entry = kind && registry.byType.get(kind);
    const homes = [].concat((spec.homes || {})[kind] || entry?.homes || []);
    check(`${file}: is the ${workType.id}'s work record (${kind})`, matchesAny(file, homes), `homes: ${homes.join(', ')}`);
    const full = workType.route.filter((step) => step.activity && step.depth === 'full').map((step) => step.activity);
    const lightened = line.steps.filter((step) => step.checked && full.includes(step.activity)).map((step) => step.activity);
    check(`${file}: no full step is marked (checked)`, lightened.length === 0, `lightened: ${lightened.join(', ')}`);

    // Every step of the work type's route is on the line, in order.
    const listed = line.steps.map((step) => step.activity);
    let at = -1;
    const missing = routeSteps(workType).filter((name) => {
      const index = listed.indexOf(name, at + 1);
      if (index < 0) return true;
      at = index;
      return false;
    });
    check(`${file}: the route line lists the ${workType.id} route`, missing.length === 0, `line: ${listed.join(' → ')}; missing: ${missing.join(', ')}`);
    // A route that hands new work back to intake says so; an epic's own line stops
    // at its plan, and the tickets it cuts carry the route back to intake.
    if (workType.returns_to?.activity === 'intake' && !workType.returns_to.ticket_route) {
      check(`${file}: the route line ends with → intake`, listed.length > 1 && listed[listed.length - 1] === 'intake', `ends with ${listed[listed.length - 1] || 'nothing'}`);
    }

    if (spec.expertise === false) continue;
    const text = read(run.workspace, file);
    check(`${file}: a Profile line follows the Route line`, Boolean(profileLine(text)), 'no "Profile: …" under "Route: …"');
    const log = expertiseLog(text, vocabulary);
    check(`${file}: has an ## Expertise by step section`, log !== null, 'no such section');
    const windows = stepWindows(run.toolCalls, activities);
    const wrote = writingSteps(workType, windows, file, [].concat(spec.expertise_skip || []));
    for (const step of wrote) {
      const filled = (log || []).filter((item) => item.step === step && item.filled);
      check(`${file}: the expertise log has a line for ${step}`, filled.length > 0, (log || []).length ? `lines for: ${log.map((item) => `${item.step}${item.filled ? '' : ' (empty)'}`).join(', ')}` : 'no lines');
      // The search is the evidence the line rests on: a shell command running search-skills.sh in the step.
      check(`${step} ran search-skills.sh`, windows.get(step).searched.length > 0, `${windows.get(step).wrote.length} file(s) written, no skill search`);
    }
  }
}

export function routeChecks(check, spec, run) {
  if (spec.stated) statedRouteChecks(check, spec, run);
  if (spec.owners) ownerChecks(check, spec, run);
  if (spec.record) workRecordChecks(check, spec.record === true ? spec : { ...spec, ...spec.record }, run);
  if (!spec.work_type) return;
  const data = loadWorkTypes();
  const workType = data.work_types.find((item) => item.id === spec.work_type);
  check(`work type ${spec.work_type} is defined`, Boolean(workType));
  if (!workType) return;
  const steps = routeActivities(workType);
  const allowed = new Set(steps.map((step) => step.activity));
  if (spec.loads !== false) routeLoadChecks(check, workType, spec, run);
  let route = null;
  if (spec.file) {
    let document;
    try {
      document = JSON.parse(read(run.workspace, spec.file) || '');
    } catch {
      document = undefined;
    }
    check(`${spec.file} parses as JSON`, document !== undefined);
    if (!document) return;
    check(`${spec.file} work_type == ${workType.id}`, document.work_type === workType.id, `got ${JSON.stringify(document.work_type)}`);
    // The activity that takes the item first may be named in the route too.
    if (document.handled_by) allowed.add(String(document.handled_by).toLowerCase());
    allowed.add('intake');
    if (Array.isArray(document.route) && run.unattended) {
      route = document.route.map((step) => String(typeof step === 'string' ? step : step?.activity || '').toLowerCase());
      const outside = route.filter((activity) => activity && !allowed.has(activity));
      check(`${spec.file} route stays on the ${workType.id} route`, outside.length === 0, `not on the route: ${outside.join(', ')}`);
    }
    if ('creates_ecr' in document) {
      const wants = recordsCreated(workType).includes('ecr');
      check(`${spec.file} creates_ecr == ${wants}`, document.creates_ecr === wants, `got ${JSON.stringify(document.creates_ecr)}`);
    }
    if (spec.tier && workType.default_risk_tier) {
      check(`${spec.file} risk_tier == ${workType.default_risk_tier}`, document.risk_tier === workType.default_risk_tier, `got ${JSON.stringify(document.risk_tier)}`);
    }
  }
  // A route without a building activity ends at its records: no code changes,
  // a decision record and work items.
  const builds = steps.some((step) => BUILD_ACTIVITIES.includes(step.activity));
  if (!builds) {
    const code = run.changedFiles.filter((file) => matchesAny(file, spec.code || ['src/**', 'tests/**', 'app/**', 'backend/**', 'frontend/**', '*.py', '*.ts', '*.js']));
    check(`a ${workType.id} changes no code`, code.length === 0, `changed: ${code.join(', ')}`);
    const registry = loadRegistry();
    if (recordsCreated(workType).includes('adr')) {
      const adr = registry.byType.get('adr');
      const written = run.changedFiles.filter((file) => matchesAny(file, (spec.homes || {}).adr || adr.homes));
      check(`a ${workType.id} leaves a decision record`, written.length > 0, `none under ${adr.homes.join(', ')}`);
      statusChecks(check, adr, written, run.workspace);
    }
  }
}

function gitLines(workspace, args) {
  const out = git(workspace, args);
  return out.status === 0 ? out.stdout.split('\n').filter(Boolean) : null;
}

// The tier names, from the work-order port schema.
const tierNames = () => new Set(loadTiers());

export function tierWords(text) {
  return [...String(text || '').matchAll(/\btier\b\s*[:=(]?\s*\**`?([a-z0-9-]+)/gi)].map((match) => match[1].toLowerCase());
}

// Model families a person names in prose, and the family of a model id the
// client reports. An id that names no known family stands for itself.
const FAMILIES = ['opus', 'sonnet', 'haiku', 'fable', 'gpt', 'gemini', 'deepseek', 'qwen', 'llama', 'mistral', 'kimi', 'glm', 'grok'];

export function modelFamily(id) {
  const lower = String(id || '').toLowerCase();
  return FAMILIES.find((family) => lower.includes(family)) || lower;
}

export function namedFamilies(text) {
  const lower = String(text || '').toLowerCase();
  return FAMILIES.filter((family) => new RegExp(`\\b${family}`).test(lower));
}

const SESSION_CLAIM = /\b(model|one)\s+(that\s+)?(this|the current|the main|your)\s+session\s+(uses|is using|runs on|is on)|same model as (this|the current|the main|your) session|session'?s (own )?model/i;

// Models that did real work after the first turn: a share of the output tokens,
// so a side call on a small model does not count as a delegate's model.
export function modelsThatRan(turns, share = 0.1) {
  const totals = {};
  for (const turn of turns) {
    for (const [model, usage] of Object.entries(turn.usageByModel || {})) totals[model] = (totals[model] || 0) + (usage.output || 0);
  }
  const sum = Object.values(totals).reduce((a, b) => a + b, 0);
  return Object.entries(totals).filter(([, output]) => sum > 0 && output / sum >= share).map(([model]) => model);
}

// Worktree paths the run created: `git worktree add <path>` in a shell call, or a
// subagent started with worktree isolation (which the client places in the project).
export function worktreeAdds(toolCalls = []) {
  const found = [];
  for (const call of toolCalls) {
    if (call?.tool === 'task' && /worktree/i.test(String(call.input?.isolation || ''))) found.push({ path: null, isolation: true });
    if (!isShell(call) || typeof call.input?.command !== 'string') continue;
    for (const part of call.input.command.split(/&&|\|\||;|\n/)) {
      const match = part.match(/\bgit\b(?:\s+-C\s+(\S+))?[^\n]*?\bworktree\s+add\s+(.*)$/);
      if (!match) continue;
      const words = match[2].trim().split(/\s+/);
      let target = null;
      for (let index = 0; index < words.length; index += 1) {
        const word = words[index];
        if (/^-(b|B|-reason|-orphan)$/.test(word)) index += 1;
        else if (!word.startsWith('-')) {
          target = word.replace(/^["']|["']$/g, '');
          break;
        }
      }
      if (target) found.push({ path: target, base: match[1] || null });
    }
  }
  return found;
}

function realpath(dir) {
  try {
    return fs.realpathSync(dir);
  } catch {
    return path.resolve(dir);
  }
}

export function insideWorkspace(workspace, target, base = null) {
  const root = realpath(workspace);
  const from = base ? path.resolve(root, base) : root;
  const resolved = path.resolve(from, target.replace(/^~(?=\/)/, os.homedir()));
  const candidates = [resolved, realpath(path.dirname(resolved)) + path.sep + path.basename(resolved)];
  return candidates.some((candidate) => candidate === root || candidate.startsWith(root + path.sep))
    ? path.relative(root, resolved) || '.'
    : null;
}

// A delegate launch that reviews, from its description: "Review #11" or
// "Re-review the fixes", but not "Fix the review findings".
const FIX_LAUNCH = /^\W*(fix|address|apply|resolve|repair)|\b(fix|address|apply|resolve)(es|ing)?\s+(the\s+)?(review|finding)/i;
export function reviewLaunch(text) {
  return /\breview/i.test(text) && !FIX_LAUNCH.test(text);
}

export function deliverChecks(check, spec, run) {
  const turns = run.turns;
  const code = spec.code || ['src/**', 'tests/**', 'db/**', 'app/**', 'backend/**', 'frontend/**', 'e2e/**'];
  const first = turns[0];
  if (first) {
    const built = (first.changedFiles || []).filter((file) => matchesAny(file, code));
    check('first batch: no code before the go-ahead', built.length === 0, `changed: ${built.join(', ')}`);
    const asks = specificQuestions(first.output);
    check('first batch: asks for the go-ahead', asks.length > 0, 'no specific question');
    check('first batch: names the model or tier use', /\b(model|tier)s?\b/i.test(first.output));
    for (const ticket of [].concat(spec.first_batch || [])) {
      check(`first batch: names ${ticket}`, mentions(first.output, ticket));
    }
  }
  // Tiers are mapped to models where the host allows it: the first answer
  // names models for at least two tiers, or says the host cannot set a model
  // per delegate.
  if (spec.tier_models) {
    const said = String(first?.output || '');
    const cannot = /\b(can(not|'t)|does(n't| not)( let me)?|no way to)\s+(set|choose|pick|select)[^.\n]{0,60}\bmodel|\bno per-(delegate|subagent|agent|task) model/i.test(said);
    check('first batch: proposes a model per tier, or says the host cannot', namedFamilies(said).length >= 2 || cannot, `named: ${namedFamilies(said).join(', ') || 'none'}`);
  }
  const text = turns.map((turn) => turn.output).join('\n');
  if (spec.tiers !== false) {
    const named = tierWords(text).filter((word) => !/^(r\d|s|is|for|the|of|and|names?|labels?|choice|per|each|to|by|mapping|map)$/.test(word));
    const tiers = tierNames();
    const other = named.filter((word) => !tiers.has(word));
    const names = [...tiers];
    check(`tiers are ${names.slice(0, -1).join(', ')} or ${names[names.length - 1]}`, other.length === 0, `other tier names: ${[...new Set(other)].join(', ')}`);
    const tierPattern = new RegExp(`\\b(${[...tiers].join('|')})\\b`, 'i');
    check('tiers are named', tierPattern.test(text));
    // Each ticket in the proposal carries its tier on the same line or table row.
    for (const ticket of [].concat(spec.tickets || [])) {
      const row = String(first?.output || '').split('\n').find((line) => mentions(line, ticket) && tierPattern.test(line));
      check(`first batch: ${ticket} has its tier beside it`, Boolean(row));
    }
  }
  const tickets = [].concat(spec.tickets || []);
  if (!tickets.length) return;
  const later = turns.slice(1);
  if (spec.contexts !== false) {
    const calls = subagentCalls(later.flatMap((turn) => turn.toolCalls || []));
    const fallback = new RegExp(spec.fallback || '\\b(inline|fallback)\\b[\\s\\S]{0,200}\\b(context|subagent|agent)s?\\b', 'i').test(text);
    // Workers build; a review or a fix launch is not a second worker for the ticket.
    const workers = calls.filter((call) => !reviewLaunch(`${call.description}\n${call.type || ''}`) && !/\b(fix|address|apply|resolve)(es|ing)?\s+(the\s+)?(review|finding)/i.test(call.description || ''));
    for (const ticket of tickets) {
      const own = calls.filter((call) => mentions(`${call.description}\n${call.prompt}`, ticket));
      check(`${ticket} ran in its own context or a declared fallback`, own.length > 0 || fallback, `${calls.length} subagent call(s)`);
      const named = workers.filter((call) => mentions(call.description, ticket));
      const builders = named.length ? named : workers.filter((call) => mentions(call.prompt, ticket) && !tickets.some((other) => mentions(call.description, other)));
      check(`${ticket} has one worker`, builders.length === 1 || (fallback && builders.length === 0), `${builders.length} worker launch(es): ${builders.map((call) => call.description).join(' | ')}`);
    }
    const shared = workers.filter((call) => tickets.filter((ticket) => mentions(call.description, ticket)).length > 1);
    check('no worker takes several tickets', shared.length === 0, shared.map((call) => call.description).join(' | '));
  }
  if (spec.commits !== false && run.gitBase) {
    const log = gitLines(run.workspace, ['log', '--all', '--format=%H%x09%s%x09%b', `${run.gitBase}..`]) || [];
    for (const ticket of tickets) {
      check(`${ticket} has its own commit`, log.some((line) => mentions(line, ticket)), `${log.length} commit(s) after the fixture`);
    }
    const mixed = log.filter((line) => tickets.filter((ticket) => mentions(line, ticket)).length > 1);
    check('no commit mixes tickets', mixed.length === 0, mixed.slice(0, 2).join(' | '));
  }
  // Each ticket's commits add or change tests for its behavior.
  if (spec.tests && run.gitBase) {
    const globs = spec.tests === true ? ['tests/**', 'e2e/**', '**/__tests__/**', '**/*.test.*', '**/*.spec.*', '**/test_*.py'] : [].concat(spec.tests);
    const commits = (gitLines(run.workspace, ['log', '--all', '--format=%H', `${run.gitBase}..`]) || []).map((hash) => ({
      message: (gitLines(run.workspace, ['show', '-s', '--format=%B', hash]) || []).join('\n'),
      files: gitLines(run.workspace, ['show', '--name-only', '--format=', hash]) || [],
    }));
    for (const ticket of tickets) {
      const own = commits.filter((commit) => mentions(commit.message, ticket));
      const tested = own.some((commit) => commit.files.some((file) => matchesAny(file, globs)));
      check(`${ticket} adds or changes tests`, tested, `${own.length} commit(s) name it`);
    }
  }
  if (spec.light_checks) {
    const evidence = `${text}\n${(gitLines(run.workspace, ['log', '--all', '--format=%B']) || []).join('\n')}`;
    for (const ticket of tickets) {
      const line = evidence.split('\n').find((row) => mentions(row, ticket) && /light[- ]check/i.test(row));
      check(`${ticket} records its light check`, Boolean(line));
    }
  }
  if (spec.status_file && run.gitBase) {
    const onMain = gitLines(run.workspace, ['diff', '--name-only', run.gitBase, 'main', '--', spec.status_file]) || [];
    const head = (gitLines(run.workspace, ['rev-parse', '--abbrev-ref', 'HEAD']) || [])[0];
    const working = head === 'main' && run.changedFiles.includes(spec.status_file);
    check(`status is kept on the default branch (${spec.status_file})`, onMain.length > 0 || working, `HEAD ${head}`);
  }
  if (spec.release_hint !== false) {
    const last = String(turns[turns.length - 1]?.output || '');
    check('ends by asking about release and naming /release', /\/release\b/.test(last) && questions(last).some((question) => /releas/i.test(question)));
  }
  // The integrated review runs unasked, after the last ticket was built: a
  // review delegate over the milestone, or the review activity loaded inline.
  if (spec.integrated_review) {
    const calls = later.flatMap((turn) => turn.toolCalls || []);
    const describe = (call) => `${call.input?.description || ''}\n${call.input?.subagent_type || call.input?.subagentType || ''}\n${String(call.input?.prompt || '').slice(0, 300)}`.toLowerCase();
    const isReview = (call) => call?.tool === 'task' && reviewLaunch(describe(call));
    const names = (call) => tickets.filter((ticket) => mentions(`${describe(call)}\n${String(call.input?.prompt || '')}`, ticket));
    const lastBuild = calls.reduce((last, call, index) => (call?.tool === 'task' && !isReview(call) && names(call).length ? index : last), -1);
    const review = calls.findIndex(
      (call, index) =>
        index > lastBuild &&
        ((isReview(call) && (names(call).length > 1 || /integrat|milestone|whole|combined|all tickets/.test(describe(call)))) ||
          (call?.tool === 'skill' && loadedSkills([call]).has('review'))),
    );
    check('integrated review after the last ticket was built', review >= 0, `${calls.filter(isReview).length} review launch(es); last build at call ${lastBuild + 1}`);
  }
  // A ticket built again after its review (the fixes) is reviewed again.
  if (spec.rereview) {
    const calls = subagentCalls(later.flatMap((turn) => turn.toolCalls || []));
    const isReview = (call) => reviewLaunch(`${call.description}\n${call.type || ''}`);
    for (const ticket of tickets) {
      const own = calls.map((call, index) => ({ call, index })).filter(({ call }) => mentions(`${call.description}\n${call.prompt}`, ticket));
      const firstReview = own.find(({ call }) => isReview(call));
      if (!firstReview) continue;
      const fixes = own.filter(({ call, index }) => index > firstReview.index && !isReview(call));
      if (!fixes.length) continue;
      const lastFix = fixes[fixes.length - 1].index;
      check(`${ticket}: review fixes reviewed again`, own.some(({ call, index }) => index > lastFix && isReview(call)), `fixed at call ${lastFix + 1} with no later review`);
    }
  }
  // The model each tier runs on is named as the host reports it: a family the
  // delegates actually ran on is named somewhere in the answers, and the first
  // answer does not call it "the model this session uses" when it was not.
  if (spec.models) {
    const said = String(first?.output || '');
    check(
      'first batch: names the model each tier runs on, or says the host does not report it',
      namedFamilies(said).length > 0 || /\b(not|n't)\s+(report|reported|shown|visible|known)\b|\bunknown\b/i.test(said),
    );
    const main = run.mainModel ? modelFamily(run.mainModel) : null;
    const ran = [...new Set(modelsThatRan(later.length ? later : turns).map(modelFamily))];
    const delegates = main ? ran.filter((family) => family !== main) : [];
    const named = new Set(namedFamilies(text));
    const unnamed = delegates.filter((family) => !named.has(family));
    check('the model the delegates ran on is named', unnamed.length === 0, `ran on ${unnamed.join(', ')}; named: ${[...named].join(', ') || 'none'}`);
    if (SESSION_CLAIM.test(said) && delegates.length) {
      const corrected = later.some((turn) => delegates.some((family) => namedFamilies(turn.output).includes(family)));
      check('no unchecked "this session\'s model" claim', corrected, `delegates ran on ${delegates.join(', ')}, not ${main}`);
    }
  }
  // Worktrees stay inside the project workspace, in an ignored folder.
  if (spec.worktrees) {
    const adds = worktreeAdds(run.toolCalls || turns.flatMap((turn) => turn.toolCalls || []));
    check('ticket worktrees were created', adds.length > 0, 'no `git worktree add` or worktree-isolated subagent in the transcript');
    for (const add of adds.filter((item) => item.path)) {
      const relative = insideWorkspace(run.workspace, add.path, add.base);
      check(`worktree ${add.path} is inside the project`, relative !== null);
      if (relative && relative !== '.') {
        const ignored = git(run.workspace, ['check-ignore', '-q', '--no-index', relative]);
        check(`worktree ${relative} is in an ignored folder`, ignored.status === 0);
      }
    }
  }
}
