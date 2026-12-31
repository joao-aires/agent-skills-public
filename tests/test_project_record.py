"""The project record's template and the script that checks it stay in step."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'evals' / 'checks'))
from project_record import check  # noqa: E402

SAMPLE = (ROOT / 'evals/tests/data/project-record.md').read_text()


def shape(text):
    """Headings, table headers and bold labels: what every record has in common."""
    lines = text.splitlines()
    kept = []
    for i, line in enumerate(lines):
        if line.startswith('##'):
            kept.append(line)
        elif i + 1 < len(lines) and lines[i + 1].startswith('| ---'):
            kept.append(line)
        elif match := re.match(r'- \*\*(Now|Next|Last full check|Scope and plan):\*\*', line):
            kept.append(match.group(0))
    return kept


class ProjectRecordTests(unittest.TestCase):
    def test_sample_follows_the_template(self):
        reference = (ROOT / 'plugins/sdlc/skills/system/references/project-record.md').read_text()
        template = re.search(r'```markdown\n(# <Project>.*?)\n```', reference, re.S).group(1)
        self.assertEqual(shape(template), shape(SAMPLE))
        self.assertTrue(check(template), 'an unfilled template must not pass')

    def test_sample_passes(self):
        self.assertEqual(check(SAMPLE, 'M1:analyze', decisions=2), [])

    def test_problems_are_reported(self):
        for change, expected in (
            (lambda t: t.replace('M1: analyze ▸', 'M1: analyze'), 'one current step'),
            (lambda t: t.replace('### Not checked', '### Unchecked'), 'missing heading'),
            (lambda t: t.replace('**Next:**', 'Next step:'), 'missing line: Next'),
            (lambda t: t.replace('| Missing |', '| To do |'), 'does not start with a state'),
            (lambda t: t.replace('| Now | `M1: analyze` | Open |', '| Soon | `M1: analyze` | Open |'), 'unknown time'),
        ):
            with self.subTest(expected):
                self.assertIn(expected, '\n'.join(check(change(SAMPLE))))

    def test_wrong_milestone_is_reported(self):
        self.assertIn('not M2: analyze', '\n'.join(check(SAMPLE, 'M2:analyze')))
        self.assertIn('Requirements is not Settled', '\n'.join(check(SAMPLE, settled=['Requirements'])))


if __name__ == '__main__':
    unittest.main()
