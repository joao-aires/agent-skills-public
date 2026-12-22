"""The work-type data, its checks against metadata and the generated tables."""
import copy
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_module():
    spec = importlib.util.spec_from_file_location('work_types', ROOT / 'scripts/work_types.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


work_types = load_module()
KNOWN = work_types.activities()
DATA = work_types.load()


def errors(mutate):
    data = copy.deepcopy(DATA)
    mutate(data)
    return work_types.validate(data, KNOWN)


def find(data, work_type_id):
    return next(w for w in data['work_types'] if w['id'] == work_type_id)


class WorkTypeTests(unittest.TestCase):
    def test_data_is_valid(self):
        self.assertEqual(work_types.validate(DATA, KNOWN), [])

    def test_generated_tables_are_current(self):
        for path, bodies in work_types.blocks(DATA, KNOWN).items():
            self.assertEqual(path.read_text(), work_types.splice(path, bodies, 'work_types.py'), path)

    def test_unknown_activity_is_rejected(self):
        found = errors(lambda d: find(d, 'feature')['route'].append({'activity': 'deploy-everything', 'depth': 'full'}))
        self.assertTrue(any('unknown activity' in e for e in found), found)

    def test_route_activity_without_a_stop_kind_is_rejected(self):
        found = errors(lambda d: d['stops'].pop('fix'))
        self.assertTrue(any('fix has no stop kind' in e for e in found), found)

    def test_unknown_stop_kind_is_rejected(self):
        found = errors(lambda d: d['stops'].update(fix='pause'))
        self.assertTrue(any('unknown kind' in e for e in found), found)

    def test_work_type_without_a_work_record_is_rejected(self):
        found = errors(lambda d: find(d, 'bug').pop('work_record'))
        self.assertIn('work type bug: missing work_record', found)

    def test_work_record_must_be_a_record_the_type_creates(self):
        found = errors(lambda d: find(d, 'bug').update(work_record={'artifact': 'srs'}))
        self.assertTrue(any("work_record 'srs' is not a record this type creates" in e for e in found), found)
        found = errors(lambda d: find(d, 'epic')['returns_to'].update(work_record={'artifact': 'pr'}))
        self.assertTrue(any("returns_to work_record 'pr'" in e for e in found), found)

    def test_records_cell_starts_with_the_work_record(self):
        names = work_types.artifact_names()
        self.assertTrue(work_types.records_text(find(DATA, 'feature'), names).startswith('Work record: ECR.'))
        self.assertIn('each ticket: issue', work_types.records_text(find(DATA, 'epic'), names))

    def test_unknown_phase_is_rejected(self):
        found = errors(lambda d: find(d, 'bug')['route'][3].update(phase='operations'))
        self.assertTrue(any('unknown phase' in e for e in found), found)

    def test_unknown_depth_is_rejected(self):
        found = errors(lambda d: find(d, 'bug')['route'][0].update(depth='deep'))
        self.assertTrue(any('unknown depth' in e for e in found), found)

    def test_signal_naming_an_unknown_work_type_is_rejected(self):
        found = errors(lambda d: d['signals'][0]['becomes'].append('rewrite'))
        self.assertTrue(any("unknown work type 'rewrite'" in e for e in found), found)

    def test_signal_text_must_name_each_work_type(self):
        found = errors(lambda d: d['signals'][2].update(becomes_text='Something else'))
        self.assertTrue(any('does not name' in e for e in found), found)

    def test_unknown_artifact_is_rejected(self):
        found = errors(lambda d: find(d, 'spike')['records'].append({'artifact': 'architecture-diff', 'action': 'create'}))
        self.assertTrue(any("unknown artifact type 'architecture-diff'" in e for e in found), found)

    def test_every_maintenance_activity_has_a_signal_or_route(self):
        def drop(d):
            for s in d['signals']:
                s['processed_by'] = [n for n in s['processed_by'] if n != 'run-operations-review']
        found = errors(drop)
        self.assertTrue(any('run-operations-review processes no signal' in e for e in found), found)

    def test_work_order_type_matches_the_work_types(self):
        found = errors(lambda d: d['work_types'].pop())
        self.assertTrue(any('work-order.schema.json work-type values' in e for e in found), found)

    def test_depth_follows_the_deepest_step_per_phase(self):
        self.assertEqual(work_types.depth(find(DATA, 'bug'), KNOWN)['design'], 'light')
        self.assertEqual(work_types.depth(find(DATA, 'bug'), KNOWN)['implementation'], 'full')
        self.assertIsNone(work_types.depth(find(DATA, 'chore'), KNOWN)['design'])


if __name__ == '__main__':
    unittest.main()
