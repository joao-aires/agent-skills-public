"""The session bootstrap: one text, delivered unchanged by each client's adapter."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
SDLC = ROOT / 'plugins/sdlc'
TEXT = SDLC / 'skills/system/references/session-bootstrap.md'
HOOK = SDLC / 'hooks/session-start'


def run_hook(*args, **env):
    clean = {k: v for k, v in os.environ.items()
             if k not in ('CLAUDE_PLUGIN_ROOT', 'CURSOR_PLUGIN_ROOT', 'CONDITOR_BOOTSTRAP')}
    return subprocess.run([str(HOOK), *args], env={**clean, **env}, capture_output=True, text=True, check=True).stdout


SEARCH = SDLC / 'skills/system/scripts/search-skills.sh'


def block(tag, resolved=True):
    text = TEXT.read_text()
    start, end = text.index(f'<{tag}>'), text.index(f'</{tag}>') + len(tag) + 3
    out = text[start:end] + '\n'
    return out.replace('{{SKILL_SEARCH}}', str(SEARCH)) if resolved else out


class SessionBootstrapTests(unittest.TestCase):
    def test_text_is_marked_and_short(self):
        text = TEXT.read_text()
        self.assertTrue(text.startswith('<conditor-session>'))
        self.assertTrue(text.rstrip().endswith('</conditor-turn>'))
        # The session block is in every session's context, the turn block in every turn: keep them small.
        self.assertLess(len(block("conditor-session", resolved=False)), 2000)
        self.assertLess(len(block('conditor-turn')), 260)

    def test_claude_code_hook_prints_the_text(self):
        hooks = json.loads((SDLC / 'hooks/hooks.json').read_text())
        entry = hooks['hooks']['SessionStart'][0]
        self.assertEqual(entry['matcher'], 'startup|clear|compact')
        self.assertIn('${CLAUDE_PLUGIN_ROOT}/hooks/session-start', entry['hooks'][0]['command'])
        self.assertEqual(run_hook(CLAUDE_PLUGIN_ROOT=str(SDLC)), block('conditor-session'))
        turn = hooks['hooks']['UserPromptSubmit'][0]['hooks'][0]['command']
        self.assertTrue(turn.endswith('/hooks/session-start" turn'))
        self.assertEqual(run_hook('turn', CLAUDE_PLUGIN_ROOT=str(SDLC)), block('conditor-turn'))

    def test_cursor_hook_prints_json_with_the_text(self):
        hooks = json.loads((SDLC / 'hooks/hooks-cursor.json').read_text())
        self.assertEqual(hooks['hooks']['sessionStart'][0]['command'], './hooks/session-start')
        output = json.loads(run_hook(CURSOR_PLUGIN_ROOT=str(SDLC)))
        self.assertEqual(output, {'additional_context': block('conditor-session')})

    def test_the_skill_search_path_is_filled_in_and_exists(self):
        self.assertIn('{{SKILL_SEARCH}}', block('conditor-session', resolved=False))
        out = run_hook(CLAUDE_PLUGIN_ROOT=str(SDLC))
        self.assertNotIn('{{SKILL_SEARCH}}', out)
        self.assertIn(f'sh "{SEARCH}" ', out)
        self.assertTrue(SEARCH.is_file())
        for adapter in ('opencode/plugin.js', 'pi/extension.ts'):
            source = (SDLC / adapter).read_text()
            self.assertIn('{{SKILL_SEARCH}}', source, adapter)
            self.assertIn('skills/system/scripts/search-skills.sh', source, adapter)

    def test_off_switch_prints_nothing(self):
        self.assertEqual(run_hook(CONDITOR_BOOTSTRAP='off', CLAUDE_PLUGIN_ROOT=str(SDLC)), '')
        self.assertEqual(run_hook(CONDITOR_BOOTSTRAP='off', CURSOR_PLUGIN_ROOT=str(SDLC)), '')
        self.assertEqual(run_hook('turn', CONDITOR_BOOTSTRAP='off', CLAUDE_PLUGIN_ROOT=str(SDLC)), '')

    def test_adapters_read_the_same_text(self):
        relative = 'skills/system/references/session-bootstrap.md'
        for adapter in ('opencode/plugin.js', 'pi/extension.ts'):
            self.assertIn(relative, (SDLC / adapter).read_text(), adapter)
        pi = json.loads((SDLC / 'package.json').read_text())['pi']
        self.assertEqual(pi['extensions'], ['./pi/extension.ts'])
        self.assertEqual(pi['skills'], ['./skills'])
        self.assertEqual(json.loads((SDLC / 'opencode/package.json').read_text())['main'], 'plugin.js')

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_opencode_plugin_injects_once_adds_the_turn_reminder_and_honours_the_switch(self):
        script = """
const m = await import(process.argv[1]);
const hooks = {};
await m.default.setup({ session: { hook: async (n, f) => { hooks[n] = f; } } });
const event = () => ({ sessionID: 's', messages: [{ role: 'user', content: [{ type: 'text', text: 'hi' }] }] });
const a = event(); await hooks.context(a); await hooks.context(a);
const later = event(); later.messages.push({ role: 'assistant', content: [] }, { role: 'user', content: [{ type: 'text', text: 'go on' }] });
await hooks.context(later); await hooks.context(later);
process.env.CONDITOR_BOOTSTRAP = 'off';
const b = event(); await hooks.context(b);
const last = later.messages[2].content;
console.log(JSON.stringify([a.messages[0].content.length, a.messages[0].content[0].text.slice(0, 18), b.messages[0].content.length, last.length, last[1].text.slice(0, 15)]));
"""
        out = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'opencode/plugin.js')],
                             capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), [2, '<conditor-session>', 1, 2, '<conditor-turn>'])


if __name__ == '__main__':
    unittest.main()
