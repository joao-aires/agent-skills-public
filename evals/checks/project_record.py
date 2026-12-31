#!/usr/bin/env python3
"""Check a project record's place and format.

Usage: project_record.py [M<n>:step] [--settled COLUMN]... [--decisions N] [--corrections N]
Run from the project folder. The template is in the sdlc project record reference.
`M2:!analyze` means that the current step is one of M2's, but no longer analyze.
"""
import re
import sys
from pathlib import Path

HEADINGS = ['## Position', '### Decisions not yet in a document', '### Corrections', '### Not checked', '## Expertise by step']
COLUMNS = ['System', 'Requirements', 'Design', 'Build and tests', 'Release and operation']
STATES = ('Settled', 'Draft', 'Outdated', 'Missing', 'Not due')
TIMES = re.compile(r'(Now|Before |Leave it)')
STATUSES = ('Open', 'Done', 'Accepted as is')


def plain(cell):
    return cell.strip().strip('*_`').strip()


def rows(block):
    """The header and the filled rows of the first table; rows that only say None do not count."""
    lines = [line.strip() for line in block.splitlines() if line.strip().startswith('|')]
    cells = [[plain(c) for c in re.split(r'(?<!\\)\|', line.strip('|'))] for line in lines]
    return cells[:1], [c for c in cells[2:] if any(re.sub(r'^(none|-|—|n/a)$', '', x, flags=re.I) for x in c)]


def section(text, heading):
    match = re.search(rf'^{re.escape(heading)}[ \t]*$(.*?)(?=^##+ |\Z)', text, re.M | re.S)
    return match.group(1) if match else ''


def check(text, step=None, settled=(), decisions=0, corrections=0):
    errors = []
    places = [m.start() if (m := re.search(rf'^{re.escape(h)}[ \t]*$', text, re.M)) else -1 for h in HEADINGS]
    errors += [f'missing heading: {h}' for h, at in zip(HEADINGS, places) if at < 0]
    if -1 not in places and places != sorted(places):
        errors.append('headings are out of order')
    route = re.search(r'^Route: epic\b.*$', text, re.M)
    closed = route and re.search(r'— closed\s*$', route.group(0))
    if not route:
        errors.append('no "Route: epic" line')
    elif route.group(0).count('▸') != (0 if closed else 1):
        errors.append('the route needs exactly one current step, or none once closed')
    if route and step:
        milestone, name = step.split(':')
        current = re.search(r'(?:\b(M\d+)\b[^→]*: )?([\w-]+) ▸', route.group(0))
        right = current and current.group(1) == milestone and (current.group(2) != name[1:] if name.startswith('!') else current.group(2) == name)
        if not right:
            errors.append(f'the current step is not {milestone}: {name}: {route.group(0)}')
    if not re.search(r'^Profile: *\S', text, re.M):
        errors.append('no "Profile:" line')
    # A command such as `collect <id> <name>` in code marks is not a placeholder.
    if re.search(r'<(n|name|state|date|Project|step|components)\b', re.sub(r'`[^`\n]*`', '', text)):
        errors.append('a template placeholder was left in')
    position = section(text, '## Position')
    labels = {label: re.search(rf'\*\*{label}:?\*\*:?[ \t]*(\S.*)', position) for label in ('Now', 'Next', 'Last full check', 'Scope and plan')}
    errors += [f'missing line: {label}' for label, found in labels.items() if not found]
    if labels['Scope and plan'] and not plain(labels['Scope and plan'].group(1)).startswith(STATES):
        errors.append('Scope and plan does not start with a state')
    header, systems = rows(position)
    if header != [COLUMNS]:
        errors.append(f'system columns are {header}')
    elif not systems:
        errors.append('no system row')
    for row in systems if header == [COLUMNS] else []:
        if len(row) != len(COLUMNS):
            errors.append(f'system row needs {len(COLUMNS)} columns: {row}')
            continue
        errors += [f'{row[0]}: "{cell}" does not start with a state' for cell in row[1:] if not cell.startswith(STATES)]
        errors += [f'{row[0]}: {column} is not Settled' for column in settled if not row[COLUMNS.index(column)].startswith('Settled')]
    if len(rows(section(text, '### Decisions not yet in a document'))[1]) < decisions:
        errors.append(f'fewer than {decisions} decisions recorded')
    listed = rows(section(text, '### Corrections'))[1]
    if len(listed) < corrections:
        errors.append(f'fewer than {corrections} corrections recorded')
    for row in listed:
        if len(row) != 4:
            errors.append(f'correction needs 4 columns: {row}')
        elif not (TIMES.match(row[1]) and row[3].startswith(STATUSES)):
            errors.append(f'correction has an unknown time or status: {row}')
    return errors


def main(args):
    step, settled = None, []
    decisions = corrections = 0
    while args:
        arg = args.pop(0)
        if arg == '--settled':
            settled.append(args.pop(0))
        elif arg == '--decisions':
            decisions = int(args.pop(0))
        elif arg == '--corrections':
            corrections = int(args.pop(0))
        else:
            step = arg
    path = Path('docs/issues/project.md')
    if not path.is_file():
        found = [str(p) for p in Path('docs').rglob('*.md') if '## Position' in p.read_text()] if Path('docs').is_dir() else []
        errors = [f'no docs/issues/project.md; a position is in {found or "no file"}']
    else:
        errors = check(path.read_text(), step, settled, decisions, corrections)
        marker = Path('.conditor.md')
        if marker.is_file() and not re.search(r'^project record:\s*\S', marker.read_text(), re.M):
            errors.append('.conditor.md has no project record line')
    print('\n'.join(errors) or 'ok', file=sys.stderr if errors else sys.stdout)
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
