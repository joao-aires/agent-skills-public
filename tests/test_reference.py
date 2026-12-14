"""The generated reference page stays in step with its sources."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('reference', ROOT / 'scripts/reference.py')
reference = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


class ReferenceTests(unittest.TestCase):
    def test_generated_tables_are_current(self):
        self.assertEqual(reference.PAGE.read_text(), reference.generate())

    def test_every_activity_appears_under_a_phase(self):
        text = reference.blocks()['phases']
        for row in reference.skill_map.build_rows():
            if row['kind'] == 'activity':
                with self.subTest(activity=row['name']):
                    self.assertIn(f'[{row["name"]}](', text)

    def test_outcomes_come_from_the_port_schemas(self):
        blocks = reference.blocks()
        for word in ('`ready`', '`needs-clarification`', '`done-with-limits`'):
            self.assertIn(word, blocks['intake-outcomes'] + blocks['stage-outcomes'])
        for tier in ('`R0`', '`R3`'):
            self.assertIn(tier, blocks['risk-tiers'])


if __name__ == '__main__':
    unittest.main()
