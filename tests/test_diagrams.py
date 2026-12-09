import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts/diagrams'))

import build  # noqa: E402
from model import Model  # noqa: E402
from svg import DISPLAY_WIDTH, MIN_FONT  # noqa: E402

DIAGRAMS = build.build()


class DiagramTests(unittest.TestCase):
    def test_committed_diagrams_are_current(self):
        committed = {path.stem for path in (ROOT / 'docs/images').glob('*.svg')}
        self.assertEqual(committed, set(DIAGRAMS))
        for name, diagram in DIAGRAMS.items():
            self.assertEqual((ROOT / f'docs/images/{name}.svg').read_text(), diagram.render(), name)

    def test_text_renders_at_least_13px_at_github_width(self):
        for path in (ROOT / 'docs/images').glob('*.svg'):
            text = path.read_text()
            width = float(re.search(r'viewBox="0 0 ([\d.]+) ', text).group(1))
            smallest = min(float(size) for size in re.findall(r'font-size="([\d.]+)"', text))
            self.assertGreaterEqual(smallest * min(1, DISPLAY_WIDTH / width), MIN_FONT, path.name)

    def test_diagrams_are_accessible_and_follow_the_theme(self):
        for name, diagram in DIAGRAMS.items():
            text = diagram.render()
            self.assertIn('prefers-color-scheme:dark', text, name)
            self.assertRegex(text, r'<title id="[^"]+">[^<]+</title>', name)
            self.assertRegex(text, r'<desc id="[^"]+">[^<]{40,}</desc>', name)

    def test_a_renamed_or_reclassified_skill_fails_the_build(self):
        model = Model()
        with self.assertRaises(KeyError):
            model.skill('no-such-skill')
        with self.assertRaises(ValueError):
            model.skill('software-architecture', 'activity')
        self.assertEqual(model.skill('intake', 'activity', 'sdlc'), 'intake')

    def test_small_text_is_rejected(self):
        from svg import Diagram
        with self.assertRaises(ValueError):
            Diagram('tiny', 880, 100, 't', 'd').text(0, 0, 'too small', 11)

    def test_roles_come_from_the_sdlc_roles_table(self):
        roles = Model().roles()
        self.assertEqual(roles['Strategy']['Founder or strategist'], 'lead')
        self.assertEqual(roles['Maintenance']['Security engineer'], 'lead')
        self.assertEqual(roles['Maintenance']['SRE'], 'lead')
        self.assertEqual(roles['Design']['Security engineer'], 'contributes')
        self.assertEqual(roles['Requirements']['Product manager'], 'lead')

    def test_business_strategy_is_not_drawn_as_an_activity(self):
        for name, diagram in DIAGRAMS.items():
            self.assertNotIn('business-strategy', diagram.render(), name)


if __name__ == '__main__':
    unittest.main()
