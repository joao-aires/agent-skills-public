"""The factory port schemas, their examples and the generated field tables."""
import copy
import importlib.util
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / 'plugins/sdlc/skills/system/references'


def load_module():
    spec = importlib.util.spec_from_file_location('ports', ROOT / 'scripts/ports.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ports = load_module()


def example(name):
    """The first example a port schema carries inline."""
    return copy.deepcopy(ports.examples(name)[0])


def errors(name, instance):
    return list(ports.validator(name, ports.load()).iter_errors(instance))


def labels(path, heading):
    """Return the 'Label:' names in the first text block after a heading."""
    text = path.read_text().split(heading, 1)[1]
    block = text.split('```text', 1)[1].split('```', 1)[0]
    return [re.match(r'^([A-Z][\w ]*):', line).group(1) for line in block.splitlines() if re.match(r'^[A-Z][\w ]*:', line)]


def field(label):
    return label.lower().replace(' ', '_')


class PortTests(unittest.TestCase):
    def test_schemas_and_examples_validate(self):
        self.assertEqual(ports.validate(), [])

    def test_readme_is_current(self):
        self.assertEqual(ports.README.read_text(), ports.generate())

    def test_every_port_in_decision_18_exists(self):
        self.assertEqual(set(ports.ORDER), set(ports.load()))

    def test_work_order_requires_acceptance_and_scope_fields(self):
        order = example('work-order')
        for key in ('acceptance', 'risk_tier', 'authority', 'stopping_point', 'workspace'):
            broken = copy.deepcopy(order)
            del broken[key]
            self.assertTrue(errors('work-order', broken), key)
        broken = copy.deepcopy(order)
        broken['authority'] = ['approve']
        self.assertTrue(errors('work-order', broken))
        broken = copy.deepcopy(order)
        broken['note'] = 'unknown fields are rejected unless prefixed x-'
        self.assertTrue(errors('work-order', broken))
        order['x-host-queue'] = 'lane-a'
        self.assertEqual(errors('work-order', order), [])

    def test_intake_outcomes_need_their_reason(self):
        self.assertTrue(errors('outcomes', {'outcome': 'rejected', 'reason': 'no'}))
        self.assertTrue(errors('outcomes', {'outcome': 'rejected', 'reason_code': 'lower-priority', 'reason': 'x'}))
        self.assertTrue(errors('outcomes', {'outcome': 'rejected', 'reason_code': 'duplicate', 'reason': 'x'}))
        self.assertEqual(errors('outcomes', {'outcome': 'rejected', 'reason_code': 'duplicate',
                                             'duplicate_of': 'PROJ-1', 'reason': 'x'}), [])
        self.assertTrue(errors('outcomes', {'outcome': 'deferred', 'reason_code': 'lower-priority', 'reason': 'x'}))
        self.assertTrue(errors('outcomes', {'outcome': 'ready', 'reason': 'x'}))

    def test_stage_outcomes_name_their_limits(self):
        record = example('return-record')
        del record['limits']
        self.assertTrue(errors('return-record', record))
        record['outcome'] = 'blocked'
        self.assertTrue(errors('return-record', record))
        record['blockers'] = ['access to the staging database']
        self.assertEqual(errors('return-record', record), [])

    def test_consequential_factors_force_r3(self):
        assessment = example('risk-tier')
        assessment['tier'] = 'R1'
        self.assertTrue(errors('risk-tier', assessment))
        assessment['factors'] = ['contained-behavior']
        self.assertEqual(errors('risk-tier', assessment), [])

    def test_decision_request_needs_two_options(self):
        request = example('decision-request')
        request['options'] = request['options'][:1]
        self.assertTrue(errors('decision-request', request))

    def test_dispatch_text_forms_use_port_fields(self):
        order = ports.load()['work-order']['properties']
        record = set(ports.load()['return-record']['properties'])
        record |= set(ports.load()['outcomes']['$defs']['stage-result']['properties'])
        for label in labels(SYSTEM / 'dispatch.md', '## Dispatch prompt'):
            self.assertIn(field(label), order, label)
        for label in labels(SYSTEM / 'dispatch.md', '## Return template'):
            self.assertIn(field(label), record, label)

    def test_renderer_reports_missing_descriptions(self):
        schemas = ports.load()
        schemas['decision-request'] = copy.deepcopy(schemas['decision-request'])
        del schemas['decision-request']['properties']['blocks']['description']
        self.assertIn('decision-request: blocks has no description', ports.validate(schemas))


if __name__ == '__main__':
    unittest.main()
