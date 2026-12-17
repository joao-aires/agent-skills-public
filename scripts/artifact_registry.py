#!/usr/bin/env python3
"""Validate the artifact type registry and generate the catalog's type tables.

Each artifact type has one reference in the artifacts skill that holds its
contract, writing guide and example. The registry maps types to references;
the reference's field table supplies the question, standard and home. The
registry owns which `sdlc` skills write each document (`written_by`), which
software types need it (`applies_to`) and the sections a type requires in it
(`type_sections`). The writer's `metadata.phase` places the document in a
phase, so the tables run phase -> documents -> sections.
"""
import argparse
import json
import os
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / 'plugins/sdlc/skills/artifacts/references'
REGISTRY = ARTIFACTS / 'artifact-registry.json'
TYPES = ARTIFACTS / 'types'
SKILLS = ROOT / 'plugins/sdlc/skills'
SOFTWARE_TYPES_PAGE = ARTIFACTS / 'software-types.md'
CATALOG = ARTIFACTS / 'catalog.md'
OUTPUT = CATALOG

SETS = {
    'standing': 'Standing document',
    'change': 'Change record',
    'part': 'Part of',
    'supporting': 'Supporting record',
    'operations': 'Operations record',
    'implementation': 'Implementation',
    'evidence': 'Validation evidence',
}
# Component software types, in the order the tables show them.
SOFTWARE_TYPES = ('frontend', 'backend', 'ai', 'library-cli')
TYPE_LABELS = {'frontend': 'Frontend', 'backend': 'Backend', 'ai': 'AI', 'library-cli': 'Library/CLI'}
# Phases in reading order; a document sits in the phase of the skill that writes it.
PHASE_ORDER = ('planning', 'requirements', 'design', 'implementation', 'testing',
               'deployment', 'maintenance', 'cross-phase')
PLANES = ('intent', 'coordination', 'system-knowledge', 'implementation', 'delivery', 'entry')
FIELDS = ('Set', 'Standard', 'Answers', 'Absorbs', 'Default home', 'Status', 'Written by')
SECTIONS = ('## Reader questions', '## Contract', '## Readiness checks', '## Handoff', '## Example')
NOT_TYPES = {'README.md', 'TEMPLATE.md'}
BLOCKS = ('standing-set', 'all-types')
# The standing set reads in the order a product is described (decision 21).
STANDING_ORDER = ('prd', 'srs', 'sdd', 'api-spec', 'security-and-privacy', 'test-plan',
                  'design-spec', 'adr', 'project-plan', 'repository-readme')


# Records that are not documents with sections: they need no sources table. Code-only work
# records its expertise list in the pull-request or issue description instead.
NO_SOURCES_TABLE = ('issue', 'pr', 'release-note', 'work-product')


def load():
    return json.loads(REGISTRY.read_text())['artifacts']


def skill_phase(name):
    """The `metadata.phase` of an `sdlc` skill, or None when the skill does not exist."""
    path = SKILLS / name / 'SKILL.md'
    if not path.is_file():
        return None
    parts = path.read_text().split('---', 2)
    meta = (yaml.safe_load(parts[1]) or {}).get('metadata') or {} if len(parts) == 3 else {}
    return meta.get('phase', 'cross-phase')


def contract_headings(text):
    """The `##` headings of the fenced template under a reference's `## Contract`."""
    match = re.search(r'^## Contract\s*$.*?^(`{3,})markdown\s*$(.*?)^\1\s*$', text, re.M | re.S)
    body = match.group(2) if match else ''
    return {h.strip() for h in re.findall(r'^## (.+)$', body, re.M)}


def types_of(entry):
    applies = entry.get('applies_to')
    return SOFTWARE_TYPES if applies == 'all' else tuple(t for t in SOFTWARE_TYPES if t in (applies or ()))


def fields(path):
    """Return the reference's field table as a dict."""
    values = {}
    for line in path.read_text().splitlines():
        match = re.match(r'^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|\s*$', line)
        if match and match.group(1) in FIELDS and match.group(1) not in values:
            values[match.group(1)] = match.group(2)
    return values


def validate():
    errors = []
    entries = load()
    seen, owned = set(), set()
    for entry in entries:
        name = entry.get('type')
        if not name:
            errors.append('registry entry missing type')
            continue
        if name in seen:
            errors.append(f'{name}: duplicate artifact type')
        seen.add(name)
        for key in ('name', 'set', 'plane', 'holds'):
            if not entry.get(key):
                errors.append(f'{name}: missing {key}')
        if entry.get('set') not in SETS:
            errors.append(f'{name}: unknown set {entry.get("set")!r}')
        if entry.get('plane') not in PLANES:
            errors.append(f'{name}: unknown plane {entry.get("plane")!r}')
        writers = entry.get('written_by')
        if not isinstance(writers, list) or not writers:
            errors.append(f'{name}: written_by must be a non-empty list of sdlc skills')
            writers = []
        for writer in writers:
            if skill_phase(writer) is None:
                errors.append(f'{name}: written_by names {writer!r}, which is not an sdlc skill')
        applies = entry.get('applies_to')
        if applies != 'all' and (not isinstance(applies, list) or not applies
                                 or any(t not in SOFTWARE_TYPES for t in applies)):
            errors.append(f'{name}: applies_to must be "all" or a list of {", ".join(SOFTWARE_TYPES)}')
        sections = entry.get('type_sections', {})
        for kind in sections:
            if kind not in types_of(entry):
                errors.append(f'{name}: type_sections names {kind!r}, which applies_to does not include')
        if entry.get('set') == 'evidence' and (writers != ['design'] or not isinstance(applies, list) or len(applies) != 1):
            errors.append(f'{name}: validation evidence is written by design for exactly one software type')
        if entry.get('set') == 'standing' and name not in STANDING_ORDER:
            errors.append(f'{name}: standing document missing from STANDING_ORDER')
        reference = entry.get('reference')
        if bool(reference) == bool(entry.get('guidance')):
            errors.append(f'{name}: needs exactly one of reference or guidance')
        if not reference:
            if not entry.get('home'):
                errors.append(f'{name}: a type without a reference needs a home')
            continue
        if reference != f'types/{name}.md':
            errors.append(f'{name}: reference must be types/{name}.md, not {reference}')
        path = ARTIFACTS / reference
        owned.add(Path(reference).name)
        if not path.is_file():
            errors.append(f'{name}: missing reference {reference}')
            continue
        text = path.read_text()
        values = fields(path)
        for field in FIELDS:
            if not values.get(field):
                errors.append(f'{reference}: missing field {field}')
        if values.get('Set') and entry.get('set') in SETS and not values['Set'].startswith(SETS[entry['set']]):
            errors.append(f'{reference}: Set field {values["Set"]!r} does not match registry set {entry["set"]}')
        for writer in writers:
            if values.get('Written by') and f'`{writer}`' not in values['Written by']:
                errors.append(f'{reference}: Written by field does not name `{writer}` from the registry')
        headings = contract_headings(text)
        for kind, names in sections.items():
            for section in names:
                if section not in headings:
                    errors.append(f'{reference}: type_sections[{kind}] names {section!r}, not a contract heading')
        if headings and name not in NO_SOURCES_TABLE and 'Sources and expertise' not in headings:
            errors.append(f'{reference}: the contract template must end with ## Sources and expertise')
        for heading in SECTIONS:
            if not re.search(r'^' + re.escape(heading) + r'\s*$', text, re.M):
                errors.append(f'{reference}: missing heading {heading}')
        for companion in entry.get('companions', []):
            owned.add(Path(companion).name)
            if not companion.startswith(f'types/{name}-'):
                errors.append(f'{name}: companion {companion} must be named types/{name}-<topic>.md')
            elif not (ARTIFACTS / companion).is_file():
                errors.append(f'{name}: missing companion {companion}')
            elif Path(companion).name not in text:
                errors.append(f'{reference}: does not link its companion {companion}')
    for path in sorted(TYPES.glob('*.md')):
        if path.name not in NOT_TYPES and path.name not in owned:
            errors.append(f'type reference has no registry entry: types/{path.name}')
    return errors


def rebase(cell):
    """Rewrite links in a reference's field cell so they resolve from the catalog."""
    def fix(match):
        target = match.group(2)
        if re.match(r'^[a-z]+:', target) or target.startswith('#'):
            return match.group(0)
        return f'{match.group(1)}({os.path.normpath("types/" + target)})'
    return re.sub(r'(\[[^]]+\])\(([^)\s]+)\)', fix, cell)


def blocks():
    entries = load()
    standing = ['| Document | Answers | Holds | Default home | Written by | Standard |',
                '| --- | --- | --- | --- | --- | --- |']
    every = ['| Plane | Type | Set | Holds | Reference or guidance |',
             '| --- | --- | --- | --- | --- |']
    rank = {name: index for index, name in enumerate(STANDING_ORDER)}
    for entry in sorted(entries, key=lambda e: rank.get(e['type'], len(rank))):
        reference = entry.get('reference')
        if entry['set'] == 'standing' and reference:
            values = fields(ARTIFACTS / reference)
            label = f'[{entry["name"]}]({reference})'
            standing.append('| ' + ' | '.join([
                label, rebase(values.get('Answers', '')), entry['holds'],
                rebase(values.get('Default home', '')), rebase(values.get('Written by', '')),
                rebase(values.get('Standard', '')),
            ]) + ' |')
    for entry in entries:
        reference = entry.get('reference')
        values = fields(ARTIFACTS / reference) if reference else {}
        set_label = rebase(values['Set']) if values.get('Set') else entry.get('set_label', SETS[entry['set']])
        every.append('| ' + ' | '.join([
            entry['plane'], entry['name'], set_label, entry['holds'],
            f'[{Path(reference).name}]({reference})' if reference else f'{entry["guidance"]}; home: {entry["home"]}',
        ]) + ' |')
    return {'standing-set': '\n'.join(standing), 'all-types': '\n'.join(every)}


def label(entry):
    """A Markdown link to the entry's reference, relative to the artifacts references folder."""
    return f'[{entry["name"]}]({entry["reference"]})' if entry.get('reference') else entry['name']


def by_phase(entries=None):
    """{phase: [entries written by a skill in that phase]} in PHASE_ORDER, registry order inside."""
    entries = entries if entries is not None else load()
    phases = {phase: [] for phase in PHASE_ORDER}
    for entry in entries:
        for phase in dict.fromkeys(skill_phase(w) for w in entry.get('written_by', [])):
            if phase in phases:
                phases[phase].append(entry)
    return {phase: items for phase, items in phases.items() if items}


def phase_table(link=label):
    """Documents by phase and software type: what every product needs, then what each type adds."""
    header = ['Phase', 'Every product'] + [f'+ {TYPE_LABELS[t]}' for t in SOFTWARE_TYPES]
    lines = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join('---' for _ in header) + ' |']
    for phase, items in by_phase().items():
        common = [link(e) for e in items if e['applies_to'] == 'all']
        cells = [f'`{phase}`', ', '.join(common) or '–']
        for kind in SOFTWARE_TYPES:
            added = [link(e) for e in items if e['applies_to'] != 'all' and kind in e['applies_to']]
            added += [f'{link(e)}: {", ".join(e["type_sections"][kind])}'
                      for e in items if kind in e.get('type_sections', {})]
            cells.append('; '.join(added) or '–')
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def type_section_table(link=label):
    """Per software type: the SDD sections it requires and the other documents and sections it adds."""
    entries = load()
    sdd = next(e for e in entries if e['type'] == 'sdd')
    lines = ['| Type | SDD sections required | Other documents and sections | Validation evidence |',
             '| --- | --- | --- | --- |']
    for kind in SOFTWARE_TYPES:
        sections = ', '.join(sdd.get('type_sections', {}).get(kind, [])) or '–'
        other = [link(e) for e in entries
                 if e['applies_to'] != 'all' and kind in e['applies_to'] and e['set'] != 'evidence']
        other += [f'{link(e)}: {", ".join(e["type_sections"][kind])}' for e in entries
                  if e is not sdd and kind in e.get('type_sections', {})]
        evidence = [link(e) for e in entries if e['set'] == 'evidence' and kind in e['applies_to']]
        lines.append(f'| {TYPE_LABELS[kind]} | {sections} | {"; ".join(other) or "–"} | {", ".join(evidence) or "–"} |')
    return '\n'.join(lines)


def splice(path, generated, note='python scripts/artifact_registry.py --write'):
    """Replace each generated block present in `path`; fail when none is present."""
    text = path.read_text()
    found = 0
    for name, body in generated.items():
        begin, end = f'<!-- BEGIN GENERATED: {name} -->', f'<!-- END GENERATED: {name} -->'
        if (begin in text) != (end in text):
            raise SystemExit(f'{path}: unbalanced generated block markers for {name}')
        if begin not in text:
            continue
        found += 1
        head, rest = text.split(begin, 1)
        _, tail = rest.split(end, 1)
        text = (f'{head}{begin}\n<!-- Generated by {note}; '
                f'do not edit by hand. -->\n\n{body}\n\n{end}{tail}')
    if not found:
        raise SystemExit(f'{path}: no generated block markers')
    return text


def pages():
    """{page: generated text} for every page this script owns tables in."""
    return {
        CATALOG: splice(CATALOG, {**blocks(), 'documents-by-phase': phase_table()}),
        SOFTWARE_TYPES_PAGE: splice(SOFTWARE_TYPES_PAGE, {'type-sections': type_section_table()}),
    }


def generate():
    return pages()[CATALOG]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='rewrite the generated catalog tables')
    parser.add_argument('--check', action='store_true', help='fail if the generated catalog tables are stale')
    args = parser.parse_args()
    errors = validate()
    if errors:
        raise SystemExit('\n'.join(errors))
    entries = load()
    generated = pages()
    if args.write:
        for path, text in generated.items():
            path.write_text(text)
            print(f'Wrote {path}')
    if args.check:
        for path, text in generated.items():
            if path.read_text() != text:
                raise SystemExit(f'{path} is stale; run python scripts/artifact_registry.py --write')
        print('Catalog and software type tables are current')
    print(f'Artifact registry valid: {len(entries)} types, '
          f'{sum(1 for e in entries if e.get("reference"))} references, '
          f'{sum(1 for e in entries if e.get("set") == "standing")} standing documents')


if __name__ == '__main__':
    main()
