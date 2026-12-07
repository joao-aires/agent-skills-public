#!/usr/bin/env python3
"""Validate the artifact type registry and generate the catalog's type tables.

Each artifact type has one reference in the artifacts skill that holds its
contract, writing guide and example. The registry maps types to references;
the reference's field table supplies the question, standard, home and writer.
"""
import argparse
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / 'plugins/sdlc/skills/artifacts/references'
REGISTRY = ARTIFACTS / 'artifact-registry.json'
TYPES = ARTIFACTS / 'types'
CATALOG = ARTIFACTS / 'catalog.md'
OUTPUT = CATALOG

SETS = {
    'standing': 'Standing document',
    'change': 'Change record',
    'part': 'Part of',
    'supporting': 'Supporting record',
    'operations': 'Operations record',
    'implementation': 'Implementation',
}
PLANES = ('intent', 'coordination', 'system-knowledge', 'implementation', 'delivery', 'entry')
FIELDS = ('Set', 'Standard', 'Answers', 'Absorbs', 'Default home', 'Status', 'Written by')
SECTIONS = ('## Reader questions', '## Contract', '## Readiness checks', '## Handoff', '## Example')
NOT_TYPES = {'README.md', 'TEMPLATE.md'}
BLOCKS = ('standing-set', 'all-types')
# The standing set reads in the order a product is described (decision 21).
STANDING_ORDER = ('prd', 'srs', 'sdd', 'api-spec', 'security-and-privacy', 'test-plan',
                  'design-spec', 'adr', 'project-plan', 'repository-readme')


def load():
    return json.loads(REGISTRY.read_text())['artifacts']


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


def generate():
    text = CATALOG.read_text()
    found = 0
    for name, body in blocks().items():
        begin, end = f'<!-- BEGIN GENERATED: {name} -->', f'<!-- END GENERATED: {name} -->'
        if (begin in text) != (end in text):
            raise SystemExit(f'{CATALOG}: unbalanced generated block markers for {name}')
        if begin not in text:
            continue
        found += 1
        head, rest = text.split(begin, 1)
        _, tail = rest.split(end, 1)
        text = (f'{head}{begin}\n<!-- Generated by python scripts/artifact_registry.py --write; '
                f'do not edit by hand. -->\n\n{body}\n\n{end}{tail}')
    if not found:
        raise SystemExit(f'{CATALOG}: no generated block markers')
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true', help='rewrite the generated catalog tables')
    parser.add_argument('--check', action='store_true', help='fail if the generated catalog tables are stale')
    args = parser.parse_args()
    errors = validate()
    if errors:
        raise SystemExit('\n'.join(errors))
    entries = load()
    if args.write:
        OUTPUT.write_text(generate())
        print(f'Wrote {OUTPUT}')
    if args.check:
        if OUTPUT.read_text() != generate():
            raise SystemExit(f'{OUTPUT} is stale; run python scripts/artifact_registry.py --write')
        print('Catalog type tables are current')
    print(f'Artifact registry valid: {len(entries)} types, '
          f'{sum(1 for e in entries if e.get("reference"))} references, '
          f'{sum(1 for e in entries if e.get("set") == "standing")} standing documents')


if __name__ == '__main__':
    main()
