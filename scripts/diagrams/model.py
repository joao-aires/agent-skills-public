"""Facts the diagrams draw, read from the repository rather than typed into them.

Skill names, kinds, phases, plugins and counts come from skill metadata through
`skill_map`; artifact types, planes and writers from the artifact registry; the
connection types from `skill_relationships`; the role matrix from the roles
table in `docs/reference.md`. A diagram that names a skill goes through `skill()`,
so a rename or a kind change fails the build instead of leaving a stale label.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for path in (ROOT / 'scripts', ROOT):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

import artifact_registry  # noqa: E402
import skill_map  # noqa: E402
import work_types as work_type_data  # noqa: E402
import skill_metadata  # noqa: E402
import skill_relationships  # noqa: E402

PHASES = ('planning', 'requirements', 'design', 'implementation', 'testing', 'deployment', 'maintenance')
STRATEGY_PHASES = ('understand', 'choose', 'commit', 'review')
# sdlc activities drawn on a transition instead of inside a phase: name -> (from phase, to phase).
GATES = {'review': ('implementation', 'testing')}
CORE_PACKS = ('sdlc', 'product', 'craft')
ROLES = ('Founder or strategist', 'Product manager', 'Architect', 'Designer', 'Engineer', 'QA', 'SRE',
         'Security engineer')
# Words in the roles table that identify each role; checked longest first.
ROLE_WORDS = (('Security engineer', 'security engineer'), ('Founder or strategist', 'founder'),
              ('Founder or strategist', 'strategist'), ('Product manager', 'product manager'),
              ('Architect', 'architect'), ('Designer', 'designer'), ('Engineer', 'engineer'), ('QA', 'qa'),
              ('SRE', 'sre'))


class Model:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.rows = skill_map.build_rows()
        self.skills = {row['name']: row for row in self.rows}
        self.used = set()

    # ---- skills -------------------------------------------------------------------------
    def skill(self, name, kind=None, plugin=None):
        """Return `name` after checking that the skill exists with the expected kind and plugin."""
        row = self.skills.get(name)
        if row is None:
            raise KeyError(f'diagram names unknown skill {name!r}')
        if kind and row['kind'] != kind:
            raise ValueError(f'diagram draws {name!r} as a {kind}, but its metadata says {row["kind"]}')
        if plugin and row['plugin'] != plugin:
            raise ValueError(f'diagram places {name!r} in {plugin}, but it is in {row["plugin"]}')
        self.used.add(name)
        return name

    def plugin(self, name):
        if name not in self.plugins():
            raise KeyError(f'diagram names unknown plugin {name!r}')
        return name

    def select(self, plugin=None, kind=None, phase=None, origin=None):
        found = [row['name'] for row in self.rows
                 if (plugin is None or row['plugin'] == plugin) and (kind is None or row['kind'] == kind)
                 and (phase is None or row['phase'] == phase) and (origin is None or row['origin'] == origin)]
        self.used.update(found)
        return found

    def phase_activities(self, phase):
        """sdlc activities whose metadata places them in `phase`, ordered for reading."""
        order = ['intake', 'setup', 'define', 'plan', 'analyze', 'design', 'implement', 'test', 'review', 'release']
        names = self.select('sdlc', 'activity', phase)
        return sorted(names, key=lambda n: (order.index(n) if n in order else len(order), n))

    def gate(self, name):
        """Return `name` after checking that its metadata places it in the phase its gate closes."""
        closes, _ = GATES[name]
        self.skill(name, 'activity', 'sdlc')
        if self.skills[name]['phase'] != closes:
            raise ValueError(f'diagram draws {name!r} as the gate that closes {closes}, '
                             f'but its metadata says {self.skills[name]["phase"]}')
        return name

    def strategy_activities(self, phase):
        """strategy activities whose metadata places them in the strategy cycle `phase`."""
        if phase not in STRATEGY_PHASES:
            raise ValueError(f'{phase!r} is not a strategy cycle phase')
        return sorted(self.select('strategy', 'activity', phase))

    def count(self, plugin=None):
        return len([r for r in self.rows if plugin is None or r['plugin'] == plugin])

    def plugins(self):
        """{plugin: pack}, from the pack each plugin.json declares."""
        packs = {}
        for path in sorted((self.root / 'plugins').glob('*/plugin.json')):
            packs[path.parent.name] = skill_metadata.plugin_pack(next(path.parent.glob('skills/*/SKILL.md')))
        return packs

    def applicability(self):
        """{plugin: 'Generic' | 'Generic support' | 'Technical'} from the package table in the source catalogue.

        The line a plugin belongs to follows applicability, not the manifest pack: the core line
        is every generic package, the stacks line every technical one (docs/concepts.md).
        """
        text = (self.root / 'docs/maintainers/sources.md').read_text()
        section = text.split('| Plugin | Applicability | Skills | Responsibility |', 1)[1].split('\n\n', 1)[0]
        found = dict(re.findall(r'^\| `([^`]+)` \| (Generic(?: support)?|Technical) \|', section, re.M))
        if set(found) != set(self.plugins()):
            raise ValueError('source catalogue package table does not match the plugin manifests')
        return found

    def core_plugins(self):
        """Generic packages: [methodology plugins], [stack-neutral discipline packs]."""
        order = ['sdlc', 'strategy', 'documentation', 'visualization']
        packs = self.plugins()
        core = [p for p, a in self.applicability().items() if a.startswith('Generic')]
        methodology = sorted((p for p in core if packs[p] in CORE_PACKS),
                             key=lambda n: (order.index(n) if n in order else len(order), n))
        disciplines = sorted(p for p in core if packs[p] not in CORE_PACKS)
        return methodology, disciplines

    def stack_plugins(self):
        return sorted(p for p, a in self.applicability().items() if a == 'Technical')

    def stack_families(self):
        """Technical packages grouped by a shared first word, such as ai or frontend: [(family, count)]."""
        names = [p.removesuffix('-development') for p in self.stack_plugins()]
        firsts = [n.split('-')[0] for n in names]
        families = {}
        for name, first in zip(names, firsts):
            family = first if firsts.count(first) > 1 else name
            families[family] = families.get(family, 0) + 1
        return sorted(families.items(), key=lambda item: (-item[1], item[0]))

    def kinds_in_use(self):
        order = ['system', 'activity', 'method', 'workflow']
        kinds = {row['kind'] for row in self.rows if row['origin'] == 'local'}
        return [k for k in order if k in kinds]

    # ---- artifacts ----------------------------------------------------------------------
    def artifacts(self):
        """[(plane, [(short label, [writing activities])])] in registry order."""
        planes = {plane: [] for plane in artifact_registry.PLANES}
        for entry in artifact_registry.load():
            reference = artifact_registry.ARTIFACTS / entry['reference'] if entry.get('reference') else None
            fields = artifact_registry.fields(reference) if reference and reference.exists() else {}
            writers = [name for name in re.findall(r'`([a-z0-9-]+)`', fields.get('Written by', ''))
                       if self.skills.get(name, {}).get('kind') == 'activity']
            self.used.update(writers)
            planes[entry['plane']].append((short_label(entry['name']), writers))
        return list(planes.items())

    # ---- work types -----------------------------------------------------------------------
    def work_types(self):
        """The work-type data, after the same validation `scripts/work_types.py --check` runs."""
        known = {name: row['phase'] for name, row in self.skills.items()
                 if row['plugin'] == 'sdlc' and row['kind'] == 'activity'}
        errors = work_type_data.validate(known=known)
        if errors:
            raise ValueError('work-type data: ' + '; '.join(errors))
        data = work_type_data.load()
        for work_type in data['work_types']:
            for step, _ in work_type_data.steps(work_type['route']):
                self.used.add(step['activity'])
        return data

    def phase_document(self, phase):
        """The short label of the first artifact type the work-type data lists for `phase`."""
        names = {entry['type']: entry['name'] for entry in artifact_registry.load()}
        return short_label(names[work_type_data.load()['phases'][phase]['artifacts'][0]])

    def route_phase(self, step):
        """The phase a route step runs in: its own override, else the activity's metadata phase."""
        return step.get('phase') or self.skills[step['activity']]['phase']

    def depth(self, work_type):
        known = {name: row['phase'] for name, row in self.skills.items()}
        return work_type_data.depth(work_type, known)

    # ---- connections --------------------------------------------------------------------
    def connection_types(self):
        return list(skill_relationships.CONNECTION_TYPES)

    # ---- roles --------------------------------------------------------------------------
    def roles(self):
        """{phase: {role: 'lead' | 'contributes'}} from the roles table in docs/reference.md."""
        text = (self.root / 'docs/reference.md').read_text()
        section = text.split('## Roles across the phases', 1)[1].split('\n## ', 1)[0]
        matrix = {}
        for line in section.splitlines():
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) < 3 or cells[0] in ('Phase', '') or set(cells[0]) <= set('- '):
                continue
            marks = {}
            for column, mark in ((cells[2], 'contributes'), (cells[1], 'lead')):
                for role in roles_in(column):
                    marks[role] = mark
            matrix[cells[0]] = marks
        return matrix


def roles_in(cell):
    """Roles named in a table cell, ignoring qualifiers such as 'or the change owner'."""
    found, rest = [], cell.lower()
    for role, word in ROLE_WORDS:
        if re.search(r'\b' + re.escape(word) + r'\b', rest):
            if role not in found:
                found.append(role)
            rest = re.sub(r'\b' + re.escape(word) + r'\b', ' ', rest)
    return found


def short_label(name):
    """'Software design description (SDD)' -> 'SDD'; other names keep their first words."""
    match = re.search(r'\(([A-Z]{2,})\)', name)
    if match:
        return match.group(1)
    return {'Repository README and developer guide': 'README and developer guide',
            'UX/UI design specification': 'UX/UI design spec', 'SLO and signal contract': 'SLO'}.get(name, name)
