"""Consistency checks for the artifact registry, type references and activities."""
import importlib.util
import json
import re
from pathlib import Path
import unittest
import unittest.mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / 'plugins/sdlc/skills/artifacts/references'
TYPES = ARTIFACTS / 'types'
SKILLS = ROOT / 'plugins/sdlc/skills'
ACTIVITY_CATALOG = SKILLS / 'system/references/catalog.md'


def load_registry_module():
    spec = importlib.util.spec_from_file_location('artifact_registry', ROOT / 'scripts/artifact_registry.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def metadata(path):
    parts = path.read_text().split('---', 2)
    return yaml.safe_load(parts[1]) if len(parts) == 3 else {}


def acquired_labels():
    data = json.loads((ROOT / 'agent-depot.json').read_text())
    labels = {}
    for value in data.get('artifacts', data).values():
        if isinstance(value, dict) and value.get('destination'):
            packaging = value.get('metadata', {}).get('packaging', {})
            labels[value['destination']] = packaging.get('labels', {})
    return labels


def skill_labels(path):
    relative = path.parent.relative_to(ROOT).as_posix()
    return acquired_labels().get(relative) or (metadata(path).get('metadata', {}) or {})


class ArtifactConsistencyTests(unittest.TestCase):
    def test_artifact_registry_is_valid(self):
        self.assertEqual(load_registry_module().validate(), [])

    def test_generated_catalog_tables_are_current(self):
        module = load_registry_module()
        self.assertEqual(module.OUTPUT.read_text(), module.generate())

    def test_every_type_reference_has_fields_and_sections(self):
        module = load_registry_module()
        for entry in module.load():
            if not entry.get('reference'):
                continue
            path = ARTIFACTS / entry['reference']
            text = path.read_text()
            with self.subTest(reference=path.name):
                fields = module.fields(path)
                for field in module.FIELDS:
                    self.assertTrue(fields.get(field), field)
                for heading in module.SECTIONS:
                    self.assertIn(heading, text)

    def test_validator_reports_an_unregistered_reference(self):
        module = load_registry_module()
        stray = TYPES / 'zz-unregistered-type.md'
        stray.write_text('# Stray\n')
        try:
            self.assertIn('type reference has no registry entry: types/zz-unregistered-type.md',
                          module.validate())
        finally:
            stray.unlink()

    def test_validator_checks_writers_types_and_sections_against_the_registry(self):
        module = load_registry_module()
        entries = module.load()
        srs = next(e for e in entries if e['type'] == 'srs')
        cases = (
            ({'written_by': ['design']}, 'Written by field does not name `design`'),
            ({'written_by': ['no-such-skill']}, "'no-such-skill', which is not an sdlc skill"),
            ({'applies_to': ['mobile']}, 'applies_to must be "all" or a list'),
            ({'applies_to': ['backend'], 'type_sections': {'frontend': ['Quality requirements']}},
             "type_sections names 'frontend', which applies_to does not include"),
            ({'type_sections': {'ai': ['No such section']}}, "'No such section', not a contract heading"),
        )
        for change, message in cases:
            with self.subTest(change=change):
                patched = [dict(e, **change) if e is srs else e for e in entries]
                with unittest.mock.patch.object(module, 'load', return_value=patched):
                    self.assertTrue(any(message in error for error in module.validate()), module.validate())

    def test_every_software_type_has_written_validation_evidence(self):
        module = load_registry_module()
        evidence = {e['applies_to'][0]: e for e in module.load() if e['set'] == 'evidence'}
        self.assertEqual(set(evidence), set(module.SOFTWARE_TYPES))
        self.assertEqual({e['type'] for e in evidence.values()},
                         {'prototype', 'contract-probe', 'evaluation-set', 'usage-examples'})
        table = module.phase_table()
        design_row = next(line for line in table.splitlines() if line.startswith('| `design`'))
        for entry in evidence.values():
            self.assertIn(f'({entry["reference"]})', design_row)

    def test_software_type_sections_are_generated(self):
        module = load_registry_module()
        self.assertEqual(module.SOFTWARE_TYPES_PAGE.read_text(), module.pages()[module.SOFTWARE_TYPES_PAGE])

    def test_catalog_shows_the_standing_set_and_topic_routing(self):
        module = load_registry_module()
        standing = [e['type'] for e in module.load() if e['set'] == 'standing']
        self.assertEqual(sorted(standing), sorted(module.STANDING_ORDER))
        text = module.CATALOG.read_text()
        for heading in ('### The standing set', '### Change records', '### Topic-to-document routing'):
            self.assertIn(heading, text)
        self.assertIn('no topic documents', text.lower())

    def test_no_artifact_guide_skills_remain(self):
        self.assertEqual(sorted(SKILLS.glob('guide-*/SKILL.md')), [])

    def test_type_references_do_not_link_guide_skills(self):
        for path in sorted(TYPES.glob('*.md')):
            with self.subTest(reference=path.name):
                self.assertNotRegex(path.read_text(), r'guide-[a-z-]+/SKILL\.md')

    def activity_names(self):
        text = ACTIVITY_CATALOG.read_text()
        start = text.index('## Core activities')
        end = text.index('## Assure')
        names = set()
        for line in text[start:end].splitlines():
            if not line.startswith('| ['):
                continue
            first = line.split('|')[1].strip()
            match = re.match(r'\[[^\]]+\]\(\.\./\.\./([^/]+)/SKILL\.md\)', first)
            if match:
                names.add(match.group(1))
        return names

    def test_activity_rows_point_to_activity_skills(self):
        names = self.activity_names()
        self.assertTrue(names)
        for name in sorted(names):
            path = SKILLS / name / 'SKILL.md'
            with self.subTest(activity=name):
                self.assertTrue(path.is_file(), path)
                labels = skill_labels(path)
                self.assertEqual(labels.get('kind'), 'activity', name)


if __name__ == '__main__':
    unittest.main()
