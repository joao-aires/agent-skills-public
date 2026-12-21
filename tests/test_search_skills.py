"""The skill search script: finds installed skills in sibling plugins by their descriptions."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'plugins/sdlc/skills/system/scripts/search-skills.sh'


def skill(base, plugin, name, description, kind='method'):
    folder = base / plugin / 'skills' / name
    folder.mkdir(parents=True)
    (folder / 'SKILL.md').write_text(
        f'---\nname: {name}\ndescription: >-\n  {description}\nmetadata:\n  kind: {kind}\n---\n\n# {name}\n')


class SearchSkillsTests(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.base)
        script = self.base / 'sdlc/skills/system/scripts/search-skills.sh'
        script.parent.mkdir(parents=True)
        shutil.copy(SCRIPT, script)
        self.script = script
        skill(self.base, 'sdlc', 'implement', 'Builds a change. Use for any implementation.', kind='activity')
        skill(self.base, 'browser-extension-development', 'browser-extension-testing',
              'Chrome MV3 tests: worker restart, popup lifecycle and messaging. Use when an extension change needs tests.')
        skill(self.base, 'frontend-development', 'ux-writing',
              'Interface copy: labels, validation and errors. Use when UI text is written or reviewed.')

    def search(self, *words):
        env = {**os.environ, 'HOME': str(self.base / 'no-home')}
        return subprocess.run(['sh', str(self.script), *words], cwd=self.base, env=env,
                              capture_output=True, text=True, check=True).stdout

    def test_finds_a_sibling_plugin_skill_by_its_description(self):
        out = self.search('browser', 'extension', 'popup', 'tests')
        first = out.splitlines()[0]
        self.assertIn('browser-extension-testing', first)
        self.assertIn('[browser-extension-development]', first)

    def test_activities_are_not_expertise(self):
        self.assertNotRegex(self.search('implementation', 'change'), r'(?m)^\S+  implement  ')

    def test_extra_folders_and_no_match(self):
        extra = self.base / 'extra'
        skill(extra, 'mine', 'tauri-desktop', 'Tauri desktop apps. Use when a desktop client is built.')
        env = {**os.environ, 'HOME': str(self.base / 'no-home'), 'CONDITOR_SKILL_PATHS': str(extra)}
        out = subprocess.run(['sh', str(self.script), 'desktop'], cwd=self.base, env=env,
                             capture_output=True, text=True, check=True).stdout
        self.assertIn('tauri-desktop', out)
        self.assertTrue(self.search('kubernetes').startswith('No installed skill matches'))

    def test_short_words_match_whole_words_and_long_ones_a_start(self):
        skill(self.base, 'mine', 'capacity-builds', 'Build capacity planning. Use when load grows.')
        skill(self.base, 'mine', 'postgresql-tuning', 'Query plans, indexes. Use when a query is slow.')
        self.assertNotIn('capacity-builds', self.search('ui'))
        self.assertNotIn('capacity-builds', self.search('ci'))
        self.assertIn('postgresql-tuning', self.search('postgres'))
        self.assertIn('ux-writing', self.search('ui'))
        skill(self.base, 'mine', 'diagnosing-bugs', 'Find the cause. Use when something fails.')
        self.assertIn('diagnosing-bugs', self.search('bug'))
        # Punctuation next to a word does not hide it, in the text or the query.
        self.assertIn('postgresql-tuning', self.search('plans.', 'slow,'))

    def test_reads_windows_line_ends_and_quoted_names(self):
        folder = self.base / 'mine/skills/tauri'
        folder.mkdir(parents=True)
        (folder / 'SKILL.md').write_bytes(
            b'---\r\nname: "tauri"\r\ndescription: \'Tauri desktop apps.\'\r\nmetadata:\r\n  kind: method\r\n---\r\n')
        first = self.search('tauri').splitlines()
        self.assertRegex(first[0], r'^\S+  tauri  \[mine\]$')
        self.assertEqual(first[1].strip(), 'Tauri desktop apps.')

    def test_follows_linked_skill_folders(self):
        # outside the sibling-plugin root, so the skill is reachable only through the link
        target = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, target)
        skill(target, 'kit', 'kubernetes-operations', 'Kubernetes rollout and probes. Use when a cluster change is made.')
        home_skills = self.base / 'no-home/.claude/skills'
        home_skills.mkdir(parents=True)
        (home_skills / 'kubernetes-operations').symlink_to(target / 'kit/skills/kubernetes-operations')
        self.assertIn('kubernetes-operations  [skills folder]', self.search('kubernetes', 'rollout'))

    def test_rejects_a_bad_count(self):
        env = {**os.environ, 'HOME': str(self.base / 'no-home')}
        run = subprocess.run(['sh', str(self.script), '-n', '0', 'popup'], cwd=self.base, env=env,
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 2)


if __name__ == '__main__':
    unittest.main()
