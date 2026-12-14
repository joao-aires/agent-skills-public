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

    def test_overview_lines_follow_package_applicability(self):
        # The core line is every generic package and the stacks line every technical one,
        # as the source catalogue's package table and the reference page count them.
        table = (ROOT / 'docs/maintainers/sources.md').read_text()
        applicability = re.findall(r'^\| `[^`]+` \| (Generic(?: support)?|Technical) \| \d+ \|', table, re.M)
        generic = sum(a.startswith('Generic') for a in applicability)
        technical = applicability.count('Technical')
        overview = DIAGRAMS['conditor-overview'].render()
        self.assertIn(f'>{generic} stack-neutral plugins<', overview)
        self.assertIn(f'>{technical} technical plugins<', overview)
        readme = re.search(r'(\d+) generic plugins and (\d+) technical ones', (ROOT / 'docs/reference.md').read_text())
        self.assertEqual((int(readme.group(1)), int(readme.group(2))), (generic, technical))
        core, disciplines = Model().core_plugins()
        self.assertEqual(len(core) + len(disciplines), generic)

    def test_review_is_the_gate_after_implementation(self):
        model = Model()
        self.assertEqual(model.gate('review'), 'review')
        model.skills = dict(model.skills, review=dict(model.skills['review'], phase='testing'))
        with self.assertRaises(ValueError):
            model.gate('review')

    def test_maintenance_activities_are_drawn_under_maintenance(self):
        maintenance = Model().phase_activities('maintenance')
        for name in ('run-quality-review', 'run-security-review', 'run-dependency-maintenance',
                     'run-product-feedback-analysis', 'run-compliance-assessment'):
            self.assertIn(name, maintenance)
        self.assertNotIn('fix', maintenance)
        self.assertIn('fix', Model().phase_activities('implementation'))
        self.assertEqual(Model().phase_activities('cross-phase'), [])

    def test_strategy_cycle_lists_every_strategy_activity_by_its_phase(self):
        model = Model()
        cycle = DIAGRAMS['strategy-cycle'].render()
        drawn = [name for phase in ('understand', 'choose', 'commit', 'review')
                 for name in model.strategy_activities(phase)]
        self.assertEqual(sorted(drawn), sorted(model.select('strategy', 'activity')))
        for name in drawn:
            self.assertIn(f'>{name}<', cycle)
        self.assertIn('>review-strategy<', cycle)
        self.assertEqual(model.strategy_activities('review'), ['review-strategy'])

    def test_business_strategy_is_not_drawn_as_an_activity(self):
        for name, diagram in DIAGRAMS.items():
            self.assertNotIn('business-strategy', diagram.render(), name)




class ScenarioTests(unittest.TestCase):
    def test_scenarios_follow_the_work_type_routes(self):
        import figures
        model = Model()
        data = model.work_types()
        steps = [('maintenance', 'support report', 'signal'), ('planning', 'intake', 'bug'),
                 ('planning', 'plan', 'tickets')]
        with self.assertRaises(ValueError):
            figures.check_scenario(model, data, 'bad', ('bug',), steps)
        with self.assertRaises(ValueError):
            figures.check_scenario(model, data, 'bad', ('bug',), [('testing', 'fix', 'repair')])
        figures.check_scenario(model, data, 'ok', ('bug',), [('implementation', 'fix', 'repair')])

    def test_cycle_draws_one_ring_per_work_type(self):
        cycle = DIAGRAMS['work-type-cycle'].render()
        for work_type in Model().work_types()['work_types']:
            self.assertIn(f'>{work_type["name"]}<', cycle)

    def test_lifecycle_ring_follows_the_work_type_data(self):
        model = Model()
        data = model.work_types()
        ring = DIAGRAMS['lifecycle-ring'].render()
        self.assertIn(f'>Work types (4 of {len(data["work_types"])})<', ring)
        for work_type in ('epic', 'feature', 'bug', 'incident'):
            self.assertIn(f'>{work_type}<', ring)
        for phase in data['phases']:
            self.assertIn(f'>{phase.capitalize()}<', ring)
            self.assertIn(f'>{model.phase_document(phase)}<', ring)


if __name__ == '__main__':
    unittest.main()
