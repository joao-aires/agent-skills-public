#!/usr/bin/env python3
"""Read every skill's classification from its metadata.

`build_rows` derives one row per skill from `SKILL.md` metadata and the
`agent-depot.json` labels of acquired skills. `scripts/reference.py` turns the
rows into the skills table in docs/reference.md; `--inventory` prints the full
maintainer classification matrix.
"""
import argparse
import json
from pathlib import Path

import yaml

try:
    from skill_metadata import local_skill_labels
except ModuleNotFoundError:
    from scripts.skill_metadata import local_skill_labels

ROOT = Path(__file__).resolve().parents[1]

def acquired_labels():
    data = json.loads((ROOT / 'agent-depot.json').read_text())
    artifacts = data.get('artifacts', data)
    labels = {}
    for value in artifacts.values():
        if isinstance(value, dict) and value.get('destination'):
            packaging = value.get('metadata', {}).get('packaging', {})
            labels[value['destination']] = packaging.get('labels', {})
    return labels

def frontmatter(path):
    parts = path.read_text().split('---', 2)
    if len(parts) != 3:
        return {}
    return yaml.safe_load(parts[1]) or {}

def build_rows():
    acquired = acquired_labels()
    rows = []
    for path in sorted((ROOT / 'plugins').glob('*/skills/*/SKILL.md')):
        relative = path.parent.relative_to(ROOT).as_posix()
        metadata = frontmatter(path)
        if relative in acquired:
            labels = acquired[relative]
            origin = 'upstream'
        else:
            labels = local_skill_labels(metadata, path)
            origin = labels['origin']
        rows.append({
            'name': metadata.get('name', path.parent.name),
            'description': ' '.join((metadata.get('description') or '').split()),
            'pack': labels.get('pack', ''),
            'domain': labels.get('domain', ''),
            'kind': labels.get('kind', ''),
            'phase': labels.get('phase', ''),
            'origin': origin,
            'scope': labels.get('scope', ''),
            'invocation': labels.get('invocation', ''),
            'role': labels.get('role', ''),
            'plugin': path.parents[2].name,
            'path': relative + '/SKILL.md',
        })
    return sorted(rows, key=lambda r: (r['pack'], r['domain'], r['kind'], r['name']))

INVENTORY_FIELDS = ('name', 'pack', 'domain', 'kind', 'phase', 'origin',
                    'scope', 'invocation', 'role', 'plugin')

def write_inventory(rows):
    print('| Skill | Pack | Domain | Kind | Phase | Origin | Scope | Invocation | Role | Plugin |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    for row in rows:
        print('| ' + ' | '.join(row[field] for field in INVENTORY_FIELDS) + ' |')

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--inventory', action='store_true',
                        help='print the maintainer classification matrix (the default)')
    parser.parse_args()
    write_inventory(sorted(build_rows(), key=lambda row: (row['plugin'], row['name'])))

if __name__ == '__main__':
    main()
