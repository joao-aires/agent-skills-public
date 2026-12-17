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


def run_hook(**env):
    clean = {k: v for k, v in os.environ.items()
             if k not in ('CLAUDE_PLUGIN_ROOT', 'CURSOR_PLUGIN_ROOT', 'CONDITOR_BOOTSTRAP')}
    return subprocess.run([str(HOOK)], env={**clean, **env}, capture_output=True, text=True, check=True).stdout


class SessionBootstrapTests(unittest.TestCase):
    def test_text_is_marked_and_short(self):
        text = TEXT.read_text()
        self.assertTrue(text.startswith('<conditor-session>'))
        self.assertTrue(text.rstrip().endswith('</conditor-session>'))
        # It is in every session's context: keep it small.
        self.assertLess(len(text), 1600)

    def test_claude_code_hook_prints_the_text(self):
        hooks = json.loads((SDLC / 'hooks/hooks.json').read_text())
        entry = hooks['hooks']['SessionStart'][0]
        self.assertEqual(entry['matcher'], 'startup|clear|compact')
        self.assertIn('${CLAUDE_PLUGIN_ROOT}/hooks/session-start', entry['hooks'][0]['command'])
        self.assertEqual(run_hook(CLAUDE_PLUGIN_ROOT=str(SDLC)), TEXT.read_text())

    def test_cursor_hook_prints_json_with_the_text(self):
        hooks = json.loads((SDLC / 'hooks/hooks-cursor.json').read_text())
        self.assertEqual(hooks['hooks']['sessionStart'][0]['command'], './hooks/session-start')
        output = json.loads(run_hook(CURSOR_PLUGIN_ROOT=str(SDLC)))
        self.assertEqual(output, {'additional_context': TEXT.read_text()})

    def test_off_switch_prints_nothing(self):
        self.assertEqual(run_hook(CONDITOR_BOOTSTRAP='off', CLAUDE_PLUGIN_ROOT=str(SDLC)), '')
        self.assertEqual(run_hook(CONDITOR_BOOTSTRAP='off', CURSOR_PLUGIN_ROOT=str(SDLC)), '')

    def test_adapters_read_the_same_text(self):
        relative = 'skills/system/references/session-bootstrap.md'
        for adapter in ('opencode/plugin.js', 'pi/extension.ts'):
            self.assertIn(relative, (SDLC / adapter).read_text(), adapter)
        pi = json.loads((SDLC / 'package.json').read_text())['pi']
        self.assertEqual(pi['extensions'], ['./pi/extension.ts'])
        self.assertEqual(pi['skills'], ['./skills'])
        self.assertEqual(json.loads((SDLC / 'opencode/package.json').read_text())['main'], 'plugin.js')

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_opencode_plugin_injects_once_and_honours_the_switch(self):
        script = """
const m = await import(process.argv[1]);
const hooks = {};
await m.default.setup({ session: { hook: async (n, f) => { hooks[n] = f; } } });
const event = () => ({ sessionID: 's', messages: [{ role: 'user', content: [{ type: 'text', text: 'hi' }] }] });
const a = event(); await hooks.context(a); await hooks.context(a);
process.env.CONDITOR_BOOTSTRAP = 'off';
const b = event(); await hooks.context(b);
console.log(JSON.stringify([a.messages[0].content.length, a.messages[0].content[0].text.slice(0, 18), b.messages[0].content.length]));
"""
        out = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'opencode/plugin.js')],
                             capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), [2, '<conditor-session>', 1])


if __name__ == '__main__':
    unittest.main()
