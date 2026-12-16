"""Regression tests for the prototype drift check."""
import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'plugins/sdlc/skills/prototype/scripts/drift_check.py'


def load():
    spec = importlib.util.spec_from_file_location('drift_check', SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DriftCheckTests(unittest.TestCase):
    def setUp(self):
        self.drift = load()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'assets').mkdir()
        (self.root / 'prototypes').mkdir()
        (self.root / 'assets/app.css').write_text(
            ':root { --primary: oklch(0.6 0.1 250); }\n.badge { color: var(--primary); }\n'
            '@media (max-width: 600px) { .row { padding: 4px; } }\n')
        (self.root / 'design-system.html').write_text('<style>.x { color: #fff; }</style>')

    def tearDown(self):
        self.tmp.cleanup()

    def page(self, html):
        (self.root / 'prototypes/inbox.html').write_text(html)
        return self.drift.main([str(self.root), '--json'])

    def test_clean_page_passes(self):
        html = ('<style>.inbox-grid { display: grid; gap: var(--space-4); }</style>'
                '<div class="inbox-grid"><span class="badge">Open</span></div>'
                '<script src="../assets/mock-data.js"></script><script>render(MOCK.items)</script>')
        self.assertEqual(self.page(html), 0)

    def test_raw_colour_in_style_block_and_attribute(self):
        findings = self.drift.check_page(self._write('<style>.inbox-grid { color: #c00; }</style>'
                                                     '<p style="background: rgb(1,2,3)">x</p>'),
                                         {'badge'})
        self.assertEqual([f['kind'] for f in findings], ['raw-colour', 'raw-colour'])

    def test_restyling_a_design_system_class(self):
        classes = self.drift.design_system_classes(self.root / 'assets')
        self.assertIn('row', classes)
        findings = self.drift.check_page(self._write('<style>.inbox .badge { padding: 0; }</style>'), classes)
        self.assertEqual([f['kind'] for f in findings], ['ds-restyle'])

    def test_layout_only_rule_on_a_design_system_class_passes(self):
        findings = self.drift.check_page(self._write('<style>.row { display: grid; gap: var(--space-2); max-width: 40rem; }</style>'),
                                         {'row'})
        self.assertEqual(findings, [])

    def test_recorded_exception_is_skipped(self):
        html = '<style>.paper { background: #fff; /* drift-ok: email stays light */ }</style>'
        self.assertEqual(self.drift.check_page(self._write(html), {'paper'}), [])

    def test_inline_records(self):
        html = '<script>const items = [{id: 1}, {id: 2}, {"id": 3}];</script>'
        findings = self.drift.check_page(self._write(html), set())
        self.assertEqual([f['kind'] for f in findings], ['inline-data'])

    def test_catalogue_and_assets_are_skipped(self):
        self.assertEqual(self.page('<p>ok</p>'), 0)

    def test_missing_assets_is_usage_error(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.drift.main([str(self.root / 'prototypes')]), 2)

    def _write(self, html):
        path = self.root / 'prototypes/page.html'
        path.write_text(html)
        return path


if __name__ == '__main__':
    unittest.main()
