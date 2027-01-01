#!/usr/bin/env python3
"""Generate the lookup tables in docs/reference.md.

    python scripts/reference.py --write    rewrite the generated tables
    python scripts/reference.py --check    fail if a generated table is stale

Activities by phase and the skill lookup come from skill metadata (through
`skill_map.build_rows`), documents by phase and software type from the
registry's writers and types, documents and homes from the
artifact registry and each type reference's field table, outcomes and risk
tiers from the port schemas, and routes from the work-type data. The page's
hand-written tables (roles, software factory) sit outside the generated blocks.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

import artifact_registry  # noqa: E402
import generated  # noqa: E402
import skill_map  # noqa: E402
import work_types  # noqa: E402
from skill_schema import SDLC_PHASES, STRATEGY_PHASES  # noqa: E402

PAGE = ROOT / 'docs/reference.md'
PORTS = ROOT / 'plugins/sdlc/skills/system/references/ports'

# The cycle each phase belongs to and what it settles.
SETTLES = {
    'planning': ('SDLC', 'Is the request ready, what is the product, and in what order is it delivered?'),
    'requirements': ('SDLC', 'What must hold, stated so it can be tested?'),
    'design': ('SDLC', 'How is it built, and which decision was made?'),
    'implementation': ('SDLC', 'The change itself, closed by review before merge'),
    'testing': ('SDLC', 'What evidence shows it works?'),
    'deployment': ('SDLC', 'Is it ready to release, and did the release work?'),
    'maintenance': ('SDLC', 'Corrective, adaptive, perfective and preventive change, and operation'),
    'understand': ('Strategy', 'What is true about customers, the market and the idea?'),
    'choose': ('Strategy', 'Where do we play, how do we win and how do we capture value?'),
    'commit': ('Strategy', 'Which bets, money, channels and capital do we commit for the period?'),
    'review': ('Strategy', 'Does the strategy still hold?'),
    'cross-phase': ('Any', 'Supports work in any phase'),
}


def table(header, rows):
    # Cells come from other generated tables, where pipes are escaped already.
    return generated.table(header, [[str(c).replace('\n', ' ') for c in row] for row in rows])


def relink(cell, base):
    """Rewrite relative links in a cell written at `base` so they resolve from docs/."""
    def fix(match):
        target = match.group(2)
        if re.match(r'^[a-z]+:', target) or target.startswith('#'):
            return match.group(0)
        path = os.path.relpath(os.path.normpath(base / target), PAGE.parent)
        return f'{match.group(1)}({path})'
    return re.sub(r'(\[[^]]+\])\(([^)\s]+)\)', fix, cell)


def link(path):
    return os.path.relpath(ROOT / path, PAGE.parent)


def activities():
    rows = [r for r in skill_map.build_rows() if r['kind'] == 'activity']
    out = []
    for phase in (*SDLC_PHASES, *STRATEGY_PHASES, 'cross-phase'):
        cycle, question = SETTLES[phase]
        names = sorted((r for r in rows if r['phase'] == phase), key=lambda r: (r['plugin'] != 'sdlc', r['name']))
        if not names:
            continue
        cell = ', '.join(f'[{r["name"]}]({link(r["path"])})' + ('' if r['plugin'] in ('sdlc', 'strategy')
                                                                 else f' ({r["plugin"]})') for r in names)
        out.append((f'`{phase}`', cycle, question, cell))
    return table(['Phase', 'Cycle', 'Settles', 'Activities'], out)


def purpose(description, limit=150):
    """The first sentence of a description, shortened for a lookup table."""
    text = re.split(r'(?<=[.!?])\s', description, maxsplit=1)[0]
    text = re.split(r',? covering ', text, maxsplit=1)[0].rstrip('.:,;')
    if len(text) > limit:
        text = text[:limit].rsplit(' ', 1)[0].rstrip(',;:-( ') + '…'
    return text.replace('|', '\\|')


def skills():
    rows = sorted(skill_map.build_rows(), key=lambda r: (r['plugin'] != 'sdlc', r['plugin'], r['name']))
    body = table(['Skill', 'Plugin', 'Kind', 'Phase', 'Purpose'],
                 [(f'[{r["name"]}]({link(r["path"])})', r['plugin'], r['kind'], r['phase'], purpose(r['description']))
                  for r in rows])
    plugins = len({r['plugin'] for r in rows})
    return f'{len(rows)} skills in {plugins} plugins.\n\n{body}'


def documents():
    rows = []
    for entry in artifact_registry.load():
        reference = entry.get('reference')
        if reference:
            path = artifact_registry.ARTIFACTS / reference
            values = artifact_registry.fields(path)
            base = path.parent
            name = f'[{entry["name"]}]({link(path.relative_to(ROOT))})'
            home = relink(values.get('Default home', ''), base)
            writer = relink(values.get('Written by', ''), base)
            kind = relink(values.get('Set', ''), base) or artifact_registry.SETS[entry['set']]
        else:
            name, home, writer = entry['name'], entry.get('home', ''), entry.get('guidance', '')
            kind = entry.get('set_label', artifact_registry.SETS[entry['set']])
        rows.append((name, kind, entry['holds'], home, writer))
    return table(['Document', 'Kind', 'Holds', 'Default home', 'Written by'], rows)


def schema(name):
    return json.loads((PORTS / f'{name}.schema.json').read_text())


def outcomes():
    defs = schema('outcomes')['$defs']
    reasons = {'needs-clarification': 'clarification-reason', 'escalate-to-product': 'escalation-reason',
               'deferred': 'deferral-reason', 'rejected': 'rejection-reason'}
    intake = []
    for item in defs['intake-outcome']['oneOf']:
        codes = defs.get(reasons.get(item['const'], ''), {}).get('oneOf', [])
        intake.append((f'`{item["const"]}`', item['description'],
                       ', '.join(f'`{c["const"]}`' for c in codes) or '–'))
    stage = [(f'`{item["const"]}`', item['description']) for item in defs['stage-outcome']['oneOf']]
    tiers = [(f'`{t["const"]}`', t['title'], t['description'], t['x-review'], t['x-evidence'], t['x-merge'])
             for t in schema('risk-tier')['$defs']['tier']['oneOf']]
    return {
        'intake-outcomes': table(['Intake outcome', 'Meaning', 'Reason codes'], intake),
        'stage-outcomes': table(['Stage outcome', 'Meaning'], stage),
        'risk-tiers': table(['Tier', 'Name', 'When', 'Review', 'Evidence', 'Merge'], tiers),
    }


def blocks():
    data, known = work_types.load(), work_types.activities()
    tables = work_types.blocks(data, known)
    routes = tables[work_types.REFERENCE]
    base = work_types.REFERENCE.parent
    return {
        'phases': activities(),
        'routes': relink(routes['work-type-routes'], base),
        'depth': routes['work-type-depth'],
        'stops': tables[work_types.TRANSITIONS]['activity-stops'],
        'documents-by-phase': relink(artifact_registry.phase_table(), artifact_registry.ARTIFACTS),
        'documents': documents(),
        **outcomes(),
        'skills': skills(),
    }


def generate():
    return generated.splice(PAGE, blocks(), 'reference.py')


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--write', action='store_true', help='rewrite the generated tables')
    parser.add_argument('--check', action='store_true', help='fail if a generated table is stale')
    args = parser.parse_args()
    text = generate()
    if args.write:
        PAGE.write_text(text)
        print(f'Wrote {PAGE.relative_to(ROOT)}')
    if args.check:
        if PAGE.read_text() != text:
            raise SystemExit(f'{PAGE.relative_to(ROOT)} is stale; run python scripts/reference.py --write')
        print('Reference tables are current')


if __name__ == '__main__':
    main()
