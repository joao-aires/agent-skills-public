/* The lifecycle data the checks are generated from, read at run time from the
 * sdlc sources rather than copied into cases:
 *
 * - artifacts/references/artifact-registry.json: which documents exist, their
 *   set, who writes them (`written_by`), which software types need them
 *   (`applies_to`) and the sections each type requires (`type_sections`);
 * - each type contract's "Default home" row: where the document lives;
 * - system/references/work-types.json: each work type's route and records.
 *
 * A field the registry does not carry yet makes the checks that depend on it
 * pending instead of failing, so the suite runs against an older registry. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const EVALS_ROOT = path.resolve(fileURLToPath(new URL('..', import.meta.url)));
const SDLC = path.join(EVALS_ROOT, '..', 'plugins', 'sdlc', 'skills');
const REFERENCES = path.join(SDLC, 'artifacts', 'references');

// The sets whose documents a phase must leave behind; supporting records and
// parts are written when the work calls for them.
export const REQUIRED_SETS = ['standing', 'evidence'];
export const SOURCES_HEADING = 'Sources and expertise';

function readJson(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

// The statuses a contract's "Status" row allows: `| Status | proposed, accepted |`.
export function statusesFromContract(text) {
  const row = String(text || '')
    .split('\n')
    .find((line) => /^\|\s*Status\s*\|/.test(line));
  if (!row) return [];
  const cell = row.split('|')[2] || '';
  const words = cell.split(/,|\bor\b/).map((word) => word.trim().toLowerCase());
  return words.every((word) => /^[a-z][a-z-]*$/.test(word)) ? words.filter(Boolean) : [];
}

// Homes a contract names: relative paths in backticks, a folder as a glob.
export function homesFromContract(text) {
  const row = String(text || '')
    .split('\n')
    .find((line) => /^\|\s*Default home\s*\|/.test(line));
  if (!row) return [];
  return [
    ...new Set(
      [...row.matchAll(/`([^`]+)`/g)]
        .map((match) => match[1].trim())
        .filter((entry) => !entry.startsWith('../') && /^[a-z0-9._-]+\//i.test(entry))
        // A placeholder segment (`prototypes/<milestone>/`) leaves its parent folder.
        .map((entry) => (entry.includes('<') ? entry.slice(0, entry.indexOf('<')).replace(/[^/]*$/, '') : entry))
        .filter(Boolean)
        .map((entry) => (entry.endsWith('/') ? `${entry}**` : entry)),
    ),
  ];
}

// Conventional repository folders for documents whose contract leaves the home
// to the project ("the design workspace", "the engineering workspace") or names
// a different default. A case's `homes` overrides any of these with the
// fixture's own home map.
const FALLBACK_HOMES = {
  'design-spec': ['docs/design/**', 'docs/ux/**'],
  ecr: ['docs/changes/**', 'docs/ecr/**'],
  'research-report': ['docs/research/**'],
  issue: ['tickets/**', 'docs/tickets/**'],
  prototype: ['prototype/**', 'prototypes/**', 'docs/design/**', 'docs/prototype/**'],
  'contract-probe': ['probes/**', 'probe/**', 'contract-probe/**', 'mocks/**', 'docs/api/**'],
  'evaluation-set': ['evals/**', 'evaluation/**', 'docs/testing/**', 'docs/ai/**'],
  'usage-examples': ['examples/**', 'docs/examples/**'],
  'compatibility-matrix': ['docs/**'],
  'api-spec': ['docs/api/**', 'openapi/**', 'api/**'],
};

// Words that name a document in a path or title, beyond its type id and name.
const ALIASES = {
  'design-spec': ['ux[-_ ]?spec', 'ux/ui', 'design specification'],
  sdd: ['software design description', 'architecture'],
  'api-spec': ['openapi', 'api[-_ ]spec', 'api specification', 'asyncapi', 'api'],
  'contract-probe': ['probe', 'mock', 'stub'],
  'evaluation-set': ['eval'],
  'usage-examples': ['example'],
  'security-and-privacy': ['security', 'privacy'],
  'test-plan': ['test[-_ ]plan'],
  'project-plan': ['project[-_ ]plan', 'plan'],
  ecr: ['change record', 'ecr'],
};

export function namePattern(entry) {
  const words = [entry.type.replace(/-/g, '[-_ ]?')];
  const abbreviation = String(entry.name || '').match(/\(([A-Z][A-Za-z/]+)\)/)?.[1];
  if (abbreviation) words.push(abbreviation.toLowerCase());
  const plain = String(entry.name || '').replace(/\s*\(.*?\)\s*/g, ' ').trim().toLowerCase();
  if (plain) words.push(plain.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
  words.push(...(ALIASES[entry.type] || []));
  return new RegExp(`(^|[^a-z])(${words.join('|')})`, 'i');
}

const cache = new Map();

// EVAL_SDLC_REFERENCES points the checks at another registry: the self-test's
// sample, or a branch's sources.
export function loadRegistry({ references = process.env.EVAL_SDLC_REFERENCES || REFERENCES } = {}) {
  if (cache.has(references)) return cache.get(references);
  const artifacts = readJson(path.join(references, 'artifact-registry.json')).artifacts || [];
  for (const entry of artifacts) {
    let contract = '';
    try {
      contract = fs.readFileSync(path.join(references, entry.reference || `types/${entry.type}.md`), 'utf8');
    } catch {
      /* a missing contract leaves the fallback home */
    }
    // The contract's homes first, then the conventional folders a project's
    // home map commonly uses for the same document.
    entry.homes = [...new Set([...homesFromContract(contract), ...(FALLBACK_HOMES[entry.type] || [])])];
    entry.pattern = namePattern(entry);
    entry.statuses = statusesFromContract(contract);
  }
  const has = (field) => artifacts.some((entry) => field in entry);
  const registry = {
    artifacts,
    byType: new Map(artifacts.map((entry) => [entry.type, entry])),
    fields: {
      written_by: has('written_by'),
      applies_to: has('applies_to'),
      type_sections: has('type_sections'),
      evidence: artifacts.some((entry) => entry.set === 'evidence'),
    },
  };
  cache.set(references, registry);
  return registry;
}

export function appliesTo(entry, softwareTypes) {
  const scope = entry.applies_to;
  if (scope === undefined || scope === 'all') return true;
  return [].concat(scope).some((type) => softwareTypes.includes(type));
}

// The documents a set of activities must leave for these component types:
// written by one of the activities, in a required set, applying to a type.
export function expectedDocuments(registry, { activities, softwareTypes, sets = REQUIRED_SETS, except = [] }) {
  return registry.artifacts.filter(
    (entry) =>
      sets.includes(entry.set) &&
      !except.includes(entry.type) &&
      [].concat(entry.written_by || []).some((name) => activities.includes(name)) &&
      appliesTo(entry, softwareTypes),
  );
}

export function requiredSections(entry, softwareTypes) {
  const table = entry.type_sections || {};
  return [...new Set(softwareTypes.flatMap((type) => [].concat(table[type] || [])))];
}

const workTypeCache = new Map();

export function loadWorkTypes(file = process.env.EVAL_WORK_TYPES || path.join(SDLC, 'system', 'references', 'work-types.json')) {
  if (!workTypeCache.has(file)) workTypeCache.set(file, readJson(file));
  return workTypeCache.get(file);
}

// The activities a work type's route may pass through, in order, including the
// per-milestone steps and a planned ticket's own route.
export function routeActivities(workType) {
  const steps = [];
  for (const step of workType.route || []) {
    if (step.activity) steps.push(step);
    for (const inner of step.steps || []) steps.push(inner);
  }
  for (const step of workType.returns_to?.ticket_route || []) steps.push(step);
  // Where the work returns names its activity in backticks ("the `deliver` workflow").
  for (const match of String(workType.returns_to?.with || '').matchAll(/`([a-z-]+)`/g)) steps.push({ activity: match[1] });
  if (workType.returns_to?.activity) steps.push({ activity: workType.returns_to.activity });
  return steps;
}

export function recordsCreated(workType) {
  return (workType.records || []).filter((record) => /create/.test(record.action)).map((record) => record.artifact);
}

// Activities that change product code; a route without one stops at records.
export const BUILD_ACTIVITIES = ['implement', 'fix'];

// The software types the registry knows: those documents apply to or require
// sections for, so a new type needs no change here.
export function softwareTypes(registry = loadRegistry()) {
  const found = new Set();
  for (const entry of registry.artifacts) {
    for (const type of [].concat(entry.applies_to === 'all' ? [] : entry.applies_to || [])) found.add(type);
    for (const type of Object.keys(entry.type_sections || {})) found.add(type);
  }
  return [...found].sort();
}

// The capability tiers a delegate can run at, from the work-order port schema
// (the `capability` property's constants), not from a list kept here.
export function loadTiers(file = process.env.EVAL_WORK_ORDER_SCHEMA || path.join(SDLC, 'system', 'references', 'ports', 'work-order.schema.json')) {
  const find = (node) => {
    if (!node || typeof node !== 'object') return null;
    if (node.capability?.oneOf) return node.capability.oneOf.map((item) => item.const).filter(Boolean);
    for (const value of Object.values(node)) {
      const found = find(value);
      if (found) return found;
    }
    return null;
  };
  return find(readJson(file)) || [];
}

// The activities a route loads, in order. A light step after a route's first
// step is a check the step before makes, so it loads nothing; the first step
// loads whatever its depth. A milestone loop contributes the same way. The
// same rule as scripts/skill_relationships.py route_successors.
export function routeLoads(workType) {
  const loaded = (steps) => steps.filter((step, index) => index === 0 || step.depth !== 'light').map((step) => step.activity);
  const sequence = [];
  for (const item of workType.route || []) {
    if (item.for_each) sequence.push(...loaded(item.steps || []));
    else if (!sequence.length || item.depth !== 'light') sequence.push(item.activity);
  }
  return sequence;
}
