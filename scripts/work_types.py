#!/usr/bin/env python3
"""Validate the work types, routes and signals, and render their tables.

`plugins/sdlc/skills/system/references/work-types.json` is the source of truth
for what kind of work was asked for (the work type), the route each type takes
through the activities and phases, the records it creates or updates, the one
record that holds its route and state (the work record) and the signals that
raise maintenance work. This script checks the data against skill
metadata, the artifact registry and the work-order port, and writes the
readable tables between generated markers:

    python scripts/work_types.py --write    rewrite the generated tables
    python scripts/work_types.py --check    fail if the data is invalid or a table is stale
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

import artifact_registry  # noqa: E402
import skill_map  # noqa: E402
from generated import cell, splice, table  # noqa: E402
from skill_schema import SDLC_PHASES as PHASES  # noqa: E402

SYSTEM = ROOT / 'plugins/sdlc/skills/system/references'
DATA = SYSTEM / 'work-types.json'
REFERENCE = SYSTEM / 'work-types.md'
CATALOG = artifact_registry.CATALOG
CONCEPTS = ROOT / 'docs/concepts.md'
WORK_ORDER = SYSTEM / 'ports/work-order.schema.json'
DEPTHS = ('full', 'light')
ACTIONS = ('create', 'update', 'create or update')
TIERS = ('R0', 'R1', 'R2', 'R3')
# How a route activity ends: the user checks its output, it asks before moving on,
# or it continues inside the implement, test and review loop without asking. Only activities
# on a route need one: the others (setup, run-*) say where they stop in their own skill.
STOPS = {
    'check': 'shows its output and stops; only the user\'s answer accepts it, and a standing go-ahead does not',
    'ask': 'presents its result, names the next step and asks before moving on',
    'continue': 'hands off to the next step without asking, inside the implement, test and review loop; the next step still runs in full, from its own first item',
}
TRANSITIONS = SYSTEM / 'transitions.md'
MARK = {'full': '●', 'light': '○', None: '–'}


def load(path=DATA):
    return json.loads(Path(path).read_text())


def activities(plugin='sdlc'):
    """{name: phase} for every activity in `plugin`, from skill metadata."""
    return {row['name']: row['phase'] for row in skill_map.build_rows()
            if row['plugin'] == plugin and row['kind'] == 'activity'}


def steps(route):
    """Flatten a route: yield (step, group label or None)."""
    for item in route:
        if 'for_each' in item:
            for step in item['steps']:
                yield step, item['for_each']
        else:
            yield item, None


def step_phase(step, known):
    return step.get('phase') or known.get(step['activity'])


def depth(work_type, known):
    """{phase: 'full' | 'light' | None}: the deepest step in each phase."""
    found = {phase: None for phase in PHASES}
    for step, _ in steps(work_type['route']):
        phase = step_phase(step, known)
        if phase in found and found[phase] != 'full':
            found[phase] = step['depth']
    return found


def validate(data=None, known=None):
    data = data or load()
    known = known or activities()
    errors = []
    artifact_types = {entry['type'] for entry in artifact_registry.load()}
    if set(data.get('phases', {})) != set(PHASES):
        errors.append(f'phases must be exactly {", ".join(PHASES)}')
    for phase, entry in data.get('phases', {}).items():
        for artifact in entry.get('artifacts', []):
            if artifact not in artifact_types:
                errors.append(f'phase {phase}: unknown artifact type {artifact!r}')
        if not entry.get('writes'):
            errors.append(f'phase {phase}: missing writes')
    ids = [w.get('id') for w in data.get('work_types', [])]
    if len(ids) != len(set(ids)):
        errors.append('duplicate work type id')

    def check_activity(where, name):
        if name not in known:
            errors.append(f'{where}: unknown activity {name!r}')

    for work_type in data.get('work_types', []):
        where = f'work type {work_type.get("id")}'
        for key in ('id', 'name', 'standard_term', 'summary', 'route', 'records'):
            if not work_type.get(key):
                errors.append(f'{where}: missing {key}')
        tier = work_type.get('default_risk_tier')
        if tier is None and not work_type.get('risk_note'):
            errors.append(f'{where}: a type without a default risk tier needs a risk_note')
        if tier is not None and tier not in TIERS:
            errors.append(f'{where}: unknown risk tier {tier!r}')
        for step, _ in steps(work_type.get('route', [])):
            check_activity(where, step.get('activity'))
            for alternative in step.get('or', []):
                check_activity(where, alternative)
                if known.get(alternative) != known.get(step.get('activity')):
                    errors.append(f'{where}: {alternative} and {step.get("activity")} sit in different phases')
            if step.get('depth') not in DEPTHS:
                errors.append(f'{where}: {step.get("activity")} has unknown depth {step.get("depth")!r}')
            phase = step_phase(step, known)
            if phase not in PHASES:
                errors.append(f'{where}: {step.get("activity")} is in unknown phase {phase!r}')
        for item in work_type.get('route', []):
            if 'for_each' in item and not item.get('steps'):
                errors.append(f'{where}: for_each {item["for_each"]} has no steps')
        if work_type.get('returns_to'):
            check_activity(where, work_type['returns_to'].get('activity'))
            for step in work_type['returns_to'].get('ticket_route', []):
                check_activity(f'{where} ticket route', step.get('activity'))
                if step.get('depth') not in DEPTHS:
                    errors.append(f'{where} ticket route: {step.get("activity")} has unknown depth '
                                  f'{step.get("depth")!r}')
        # The work record is one of the records the type creates; it holds the route line.
        created = {r.get('artifact') for r in work_type.get('records', []) if 'create' in str(r.get('action'))}
        for label, holder in (('work_record', work_type), ('returns_to work_record', work_type.get('returns_to') or {})):
            record = holder.get('work_record')
            if record is None:
                if holder is work_type:
                    errors.append(f'{where}: missing work_record')
                continue
            if record.get('artifact') not in created:
                errors.append(f'{where}: {label} {record.get("artifact")!r} is not a record this type creates')
        for record in work_type.get('records', []):
            if record.get('artifact') not in artifact_types:
                errors.append(f'{where}: unknown artifact type {record.get("artifact")!r}')
            if record.get('action') not in ACTIONS:
                errors.append(f'{where}: unknown action {record.get("action")!r}')
    for signal in data.get('signals', []):
        where = f'signal {signal.get("signal")}'
        for key in ('signal', 'examples', 'becomes', 'becomes_text', 'basis'):
            if not signal.get(key):
                errors.append(f'{where}: missing {key}')
        if not signal.get('processed_by') and not signal.get('processed_by_text'):
            errors.append(f'{where}: needs processed_by or processed_by_text')
        for name in signal.get('processed_by', []):
            check_activity(where, name)
        for name in signal.get('becomes', []):
            if name not in ids:
                errors.append(f'{where}: unknown work type {name!r}')
            elif data_name(data, name).lower() not in signal.get('becomes_text', '').lower():
                errors.append(f'{where}: becomes_text does not name {data_name(data, name)}')
    # Every activity on a route says how it stops.
    stops = data.get('stops', {})
    for name, kind in stops.items():
        check_activity('stops', name)
        if kind not in STOPS:
            errors.append(f'stops: {name} has unknown kind {kind!r}')
    on_routes = {step.get('activity') for w in data.get('work_types', []) for step, _ in steps(w.get('route', []))}
    on_routes |= {s.get('activity') for w in data.get('work_types', []) for s in (w.get('returns_to') or {}).get('ticket_route', [])}
    for name in sorted(on_routes - set(stops) - {None}):
        errors.append(f'stops: route activity {name} has no stop kind')
    # Every maintenance activity processes a signal or runs in a route.
    used = {step.get('activity') for w in data.get('work_types', []) for step, _ in steps(w.get('route', []))}
    used |= {alt for w in data.get('work_types', []) for step, _ in steps(w.get('route', [])) for alt in step.get('or', [])}
    used |= {name for s in data.get('signals', []) for name in s.get('processed_by', [])}
    for name, phase in sorted(known.items()):
        if phase == 'maintenance' and name not in used:
            errors.append(f'maintenance activity {name} processes no signal and runs in no route')
    # The work order's `type` is one of these work types.
    schema = json.loads(WORK_ORDER.read_text())
    enum = [o['const'] for o in schema.get('$defs', {}).get('work-type', {}).get('oneOf', [])]
    if not enum:
        errors.append('work-order.schema.json has no work-type values at $defs/work-type/oneOf')
    elif enum != ids:
        errors.append(f'work-order.schema.json work-type values {enum} differ from {ids}')
    return errors


def data_name(data, work_type_id):
    return next(w['name'] for w in data['work_types'] if w['id'] == work_type_id)


# ---- rendering -----------------------------------------------------------------------------

def code(name):
    return f'`{name}`'


def step_text(step):
    names = ' or '.join(code(n) for n in [step['activity']] + step.get('or', []))
    notes = []
    if step['depth'] == 'light':
        notes.append('light')
    if step.get('does'):
        notes.append(step['does'])
    return names + (f' ({": ".join(notes)})' if notes else '')


def route_text(work_type):
    parts = []
    for item in work_type['route']:
        if 'for_each' in item:
            inner = ' → '.join(step_text(s) for s in item['steps'])
            parts.append(f'for each {item["for_each"]}: {inner}')
        else:
            parts.append(step_text(item))
    text = ' → '.join(parts)
    if work_type.get('returns_to'):
        back = work_type['returns_to']
        text += f'; returns to {code(back["activity"])} with {back["with"]}'
        if back.get('ticket_route'):
            text += ', each as ' + ' → '.join(step_text(s) for s in back['ticket_route'])
    return text


def artifact_names():
    return {entry['type']: entry['name'] for entry in artifact_registry.load()}


def work_record_text(record, names):
    return short(names[record['artifact']]) + (f' ({record["note"]})' if record.get('note') else '')


def records_text(work_type, names):
    head = f'Work record: {work_record_text(work_type["work_record"], names)}'
    ticket = (work_type.get('returns_to') or {}).get('work_record')
    if ticket:
        head += f'; each ticket: {work_record_text(ticket, names)}'
    by_action = {}
    for record in work_type['records']:
        label = short(names[record['artifact']]) + (f' ({record["note"]})' if record.get('note') else '')
        by_action.setdefault(record['action'], []).append(label)
    order = (('create', 'Creates'), ('create or update', 'Creates or updates'), ('update', 'Updates'))
    return '. '.join([head] + [f'{title}: {", ".join(by_action[a])}' for a, title in order if a in by_action]) + '.'


def short(name):
    """'Software design description (SDD)' -> 'SDD'; 'Pull request' -> 'pull request'."""
    if name.endswith(')') and name[name.rindex('(') + 1:-1].isupper():
        return name[name.rindex('(') + 1:-1]
    if name[:2].isupper():  # an abbreviation first: 'API specification' stays as it is
        return name.replace('UX/UI design specification', 'UX/UI design spec')
    return name[0].lower() + name[1:]


def tier_text(work_type):
    return work_type['default_risk_tier'] or work_type['risk_note']


def blocks(data=None, known=None):
    data = data or load()
    known = known or activities()
    names = artifact_names()
    types = data['work_types']
    routes = table(['Work type', 'Standard term', 'Route', 'Records', 'Default tier'], [
        (f'`{w["id"]}`', cell(w['standard_term']), cell(route_text(w)), cell(records_text(w, names)),
         cell(tier_text(w))) for w in types])
    depth_rows = []
    for w in types:
        found = depth(w, known)
        depth_rows.append([f'`{w["id"]}`'] + [MARK[found[p]] for p in PHASES])
    depths = table(['Work type'] + [p.capitalize() for p in PHASES], depth_rows)
    signals = table(['Signal', 'Examples', 'Processed by', 'Becomes', 'Basis'], [
        [cell(text) for text in (
            s['signal'], s['examples'],
            ', '.join(code(n) for n in s['processed_by']) or s['processed_by_text'],
            s['becomes_text'], s['basis'])] for s in data['signals']])
    # Which work types create or update each record, in registry order.
    created, updated = {}, {}
    for w in types:
        for record in w['records']:
            if 'create' in record['action']:
                created.setdefault(record['artifact'], {}).setdefault(f'`{w["id"]}`', []).append(record.get('note', ''))
            if 'update' in record['action']:
                updated.setdefault(record['artifact'], []).append(f'`{w["id"]}`')
    rows = []
    for entry in artifact_registry.load():
        name = entry['type']
        if name in created or name in updated:
            label = f'[{entry["name"]}]({entry["reference"]})' if entry.get('reference') else entry['name']
            # A type that creates the record twice, as an epic does its issue and its tickets, names both roles.
            makes = [i + (f' ({", ".join(notes)})' if len(notes) > 1 else '') for i, notes in created.get(name, {}).items()]
            rows.append((label, ', '.join(makes) or '–', ', '.join(updated.get(name, [])) or '–'))
    records = table(['Record', 'Created by', 'Updated by'], rows)
    stop_rows = [(f'`{name}`', f'`{kind}`', STOPS[kind]) for name, kind in data['stops'].items()]
    stop_table = table(['Activity', 'Stop', 'What it does when its step ends'], stop_rows)
    return {TRANSITIONS: {'activity-stops': stop_table},
            REFERENCE: {'work-type-routes': routes, 'work-type-depth': depths, 'work-type-signals': signals},
            CATALOG: {'work-type-records': records},
            CONCEPTS: {'work-type-signals': signals}}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--write', action='store_true', help='rewrite the generated tables')
    parser.add_argument('--check', action='store_true', help='fail if a generated table is stale')
    args = parser.parse_args()
    data, known = load(), activities()
    errors = validate(data, known)
    if errors:
        raise SystemExit('\n'.join(errors))
    for path, bodies in blocks(data, known).items():
        text = splice(path, bodies, 'work_types.py')
        if args.write:
            path.write_text(text)
            print(f'Wrote {path.relative_to(ROOT)}')
        if args.check and path.read_text() != text:
            raise SystemExit(f'{path.relative_to(ROOT)} is stale; run python scripts/work_types.py --write')
    print(f'Work types valid: {len(data["work_types"])} types, {len(data["signals"])} signals')


if __name__ == '__main__':
    main()
