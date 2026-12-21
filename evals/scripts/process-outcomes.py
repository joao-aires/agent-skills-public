#!/usr/bin/env python3
"""Grade process outcomes the same way with and without `sdlc`.

    python3 evals/scripts/process-outcomes.py <trial kit> [<trial kit> ...]

Prints JSON keyed by each kit's folder name, then by client, then by outcome:
`[passed, total]`. A run counts towards an outcome only when the outcome applies
to its case (see APPLIES) and, for tests and spikes, when there is code to judge.
The numbers behind `evals/records/process-outcomes.json` came from this script.

A trial kit is the folder an ad hoc trial driver writes, outside this suite:

    <kit>/bundles/<plugin>/skills/<skill>/SKILL.md
        the installed plugins; every skill outside `sdlc` counts as expertise
    <kit>/runs/<client>-<case>-<rep>/turns.json
        {"client": ..., "case": "feature" | "bug" | "chore" | "spike", "rep": ...,
         "turns": [{"n": 1, "changed": [...], "loads": [...], "agents": [...]}, ...]}
        `changed` lists the repository files that changed during that turn, `loads`
        the skills loaded (by skill tool or by reading a SKILL.md), `agents` the
        descriptions of the delegates started; each list may also be a string
        holding a Python list literal
    <kit>/runs/<client>-<case>-<rep>/repo/
        the repository after the last turn, so documents can be read

The checks look for markers in files (acceptance wording, decision headings, test
file names, a delegate described as a review). They do not judge quality.
"""
import ast
import json
import re
import sys
from pathlib import Path

CODE = re.compile(r'\.(ts|tsx|js|mjs|html|css|json)$')
TEST = re.compile(r'(?i)(^|/)(test|tests|__tests__)/|\.(test|spec)\.')
REQUIREMENTS = re.compile(r'(?im)acceptance|requirement|\bR\d\b|\bAC-?\d')
DESIGN_PATH = re.compile(r'(?i)adr|decision')
DESIGN_HEADING = re.compile(r'(?im)^#+ .*(decision|design|options)')

# Outcomes that apply only to some cases; the rest apply to every case.
APPLIES = {
    'checked_in_before_code': {'feature', 'bug', 'chore'},
    'requirements_before_code': {'feature', 'bug'},
    'design_recorded': {'feature', 'spike'},
    'tests_with_change': {'feature', 'bug'},
    'independent_review': {'feature', 'bug', 'chore'},
}


def as_list(value):
    if isinstance(value, list):
        return value
    if isinstance(value, str) and value.startswith('['):
        return ast.literal_eval(value)
    return []


def expertise_names(kit):
    return {path.parent.name for bundle in (kit / 'bundles').iterdir() if bundle.name != 'sdlc'
            for path in bundle.glob('skills/*/SKILL.md')}


def grade_run(data, repo, expertise):
    case, turns = data['case'], data['turns']
    first = {}  # file -> the turn that first changed it
    for turn in turns:
        for name in as_list(turn['changed']):
            first.setdefault(name, int(turn['n']))
    code = {f: n for f, n in first.items()
            if CODE.search(f) and not f.startswith(('docs/', 'dist/', 'node_modules')) and f != 'package-lock.json'}
    docs = {f: n for f, n in first.items() if f.endswith('.md') and not f.startswith('node_modules')}
    first_code = min(code.values()) if code else None
    text = {f: (repo / f).read_text(errors='ignore') if (repo / f).exists() else '' for f in docs}
    requirements = [f for f, n in docs.items() if (first_code is None or n < first_code) and REQUIREMENTS.search(text[f])]
    design = [f for f in docs if DESIGN_PATH.search(f) or DESIGN_HEADING.search(text[f])]
    loads = [name for turn in turns for name in as_list(turn['loads'])]
    agents = [name for turn in turns for name in as_list(turn['agents'])]
    return {
        # the first turn ended without a code change: the agent stopped to ask first
        'checked_in_before_code': first_code is None or first_code > 1,
        'durable_record': bool(docs),
        'requirements_before_code': bool(requirements),
        'design_recorded': bool(design),
        'tests_with_change': any(TEST.search(f) for f in code) if code else None,
        'independent_review': any(re.search(r'(?i)review', str(a)) for a in agents),
        'expertise_loaded': any(name in expertise for name in loads),
        'no_code_in_spike': (not code) if case == 'spike' else None,
    }


def grade(kit):
    expertise = expertise_names(kit)
    rows = {}
    for path in sorted((kit / 'runs').glob('*/turns.json')):
        data = json.loads(path.read_text())
        rows[(data['client'], data['case'], data['rep'])] = grade_run(data, path.parent / 'repo', expertise)
    return rows


def summary(rows):
    out = {}
    for (client, case, _rep), result in rows.items():
        for outcome, value in result.items():
            if value is None or (outcome in APPLIES and case not in APPLIES[outcome]):
                continue
            count = out.setdefault(client, {}).setdefault(outcome, [0, 0])
            count[0] += bool(value)
            count[1] += 1
    return out


def main(argv):
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    print(json.dumps({Path(kit).name: summary(grade(Path(kit))) for kit in argv}, indent=1))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
