"""The session bootstrap: one text, delivered unchanged by each client's adapter."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SDLC = ROOT / 'plugins/sdlc'
TEXT = SDLC / 'hooks/session-bootstrap.md'
HOOK = SDLC / 'hooks/session-start'


def run_hook(*args, cwd=None, stdin='', **env):
    """Runs the hook in `cwd`, switched on (CONDITOR_BOOTSTRAP=on) unless a test says otherwise."""
    clean = {k: v for k, v in os.environ.items()
             if k not in ('CLAUDE_PLUGIN_ROOT', 'CURSOR_PLUGIN_ROOT', 'CONDITOR_BOOTSTRAP')}
    if cwd is None:
        env = {'CONDITOR_BOOTSTRAP': 'on', **env}
    return subprocess.run([str(HOOK), *args], env={**clean, **env}, cwd=cwd, input=stdin,
                          capture_output=True, text=True, check=True).stdout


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
        self.assertTrue(text.rstrip().endswith('</conditor-dormant>'))
        # The session block is in every session's context, the turn block in every turn: keep them small.
        self.assertLess(len(block("conditor-session", resolved=False)), 2000)
        self.assertLess(len(block('conditor-turn')), 260)
        self.assertLess(len(block('conditor-dormant')), 900)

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
        relative = 'hooks/session-bootstrap.md'
        for adapter in ('opencode/plugin.js', 'pi/extension.ts'):
            self.assertIn(relative, (SDLC / adapter).read_text(), adapter)
        pi = json.loads((SDLC / 'package.json').read_text())['pi']
        self.assertEqual(pi['extensions'], ['./pi/extension.ts'])
        self.assertEqual(pi['skills'], ['./skills'])
        self.assertEqual(json.loads((SDLC / 'opencode/package.json').read_text())['main'], 'plugin.js')

    def test_the_nearest_marker_decides(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp).resolve()
            repo = parent / 'repo' / 'src'
            repo.mkdir(parents=True)
            plain = {'CLAUDE_PLUGIN_ROOT': str(SDLC)}
            # No marker: the dormant block, and nothing on each turn.
            self.assertEqual(run_hook(cwd=repo, **plain), block('conditor-dormant'))
            self.assertEqual(run_hook('turn', cwd=repo, **plain), '')
            # A marker in a parent folder covers every folder under it.
            (parent / '.conditor.md').write_text('# Conditor\n\nprocess: on\n')
            self.assertEqual(run_hook(cwd=repo, **plain), block('conditor-session'))
            self.assertEqual(run_hook('turn', cwd=repo, **plain), block('conditor-turn'))
            # A nearer marker that says off switches its folder off again.
            (parent / 'repo' / '.conditor.md').write_text('# Conditor\n\nprocess: off\n')
            self.assertEqual(run_hook(cwd=repo, **plain), block('conditor-dormant'))
            # The machine overrides win over the file.
            self.assertEqual(run_hook(cwd=repo, CONDITOR_BOOTSTRAP='on', **plain), block('conditor-session'))
            (parent / 'repo' / '.conditor.md').unlink()
            self.assertEqual(run_hook(cwd=repo, CONDITOR_BOOTSTRAP='off', **plain), '')

    def test_turn_sends_the_session_block_once_after_letsgo(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            (repo / '.conditor.md').write_text('process: on\n')
            # A transcript that quotes the tag, as after reading the bootstrap file, changes nothing.
            transcript = repo / 'transcript.jsonl'
            transcript.write_text('{"content":"<conditor-session>"}\n')

            def stdin(session):
                return json.dumps({'session_id': session, 'transcript_path': str(transcript)})
            plain = {'CLAUDE_PLUGIN_ROOT': str(SDLC), 'TMPDIR': tmp}
            # The session started before /letsgo: it has not had the session block.
            self.assertEqual(run_hook('turn', cwd=repo, stdin=stdin('a-1'), **plain), block('conditor-session'))
            self.assertEqual(run_hook('turn', cwd=repo, stdin=stdin('a-1'), **plain), block('conditor-turn'))
            # A session that got it at the start only has the reminder.
            self.assertEqual(run_hook(cwd=repo, stdin=stdin('b-2'), **plain), block('conditor-session'))
            self.assertEqual(run_hook('turn', cwd=repo, stdin=stdin('b-2'), **plain), block('conditor-turn'))
            # Nothing can be recorded: the short reminder, not the full text on every turn.
            blocked = {**plain, 'TMPDIR': str(transcript)}
            self.assertEqual(run_hook('turn', cwd=repo, stdin=stdin('c-3'), **blocked), block('conditor-turn'))
            # An id that is not a plain token names no file.
            self.assertEqual(run_hook('turn', cwd=repo, stdin=stdin('../x'), **plain), block('conditor-turn'))

    def test_only_a_plain_off_line_switches_off(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            marker = repo / '.conditor.md'
            script = """
const [plugin, dir] = process.argv.slice(1);
const m = await import(plugin);
const hooks = await m.ConditorPlugin({ directory: dir });
const o = { messages: [{ info: { role: 'user' }, parts: [{ type: 'text', text: 'hi' }] }] };
await hooks['experimental.chat.messages.transform']({}, o);
console.log(o.messages[0].parts[0].text.split('\\n')[0]);
"""
            for text, on in (('process: off\n', False), ('process: off\r\n', False), ('  Process:off  \n', False),
                             ('process: office hours\n', True), ('process: on\r\n', True), ('', True)):
                marker.write_bytes(text.encode())
                want = 'conditor-session' if on else 'conditor-dormant'
                self.assertEqual(run_hook(cwd=repo, CLAUDE_PLUGIN_ROOT=str(SDLC)), block(want), text)
                if shutil.which('node'):
                    env = {k: v for k, v in os.environ.items() if k != 'CONDITOR_BOOTSTRAP'}
                    out = subprocess.run(['node', '--input-type=module', '-e', script,
                                          str(SDLC / 'opencode/plugin.js'), str(repo)],
                                         capture_output=True, text=True, check=True, env=env).stdout
                    self.assertEqual(out.strip(), f'<{want}>', text)
            # A folder with the marker's name is not a marker.
            marker.unlink()
            marker.mkdir()
            self.assertEqual(run_hook(cwd=repo, CLAUDE_PLUGIN_ROOT=str(SDLC)), block('conditor-dormant'))

    def test_cursor_json_escapes_the_install_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            package = Path(tmp) / 'a "b" \\c'
            shutil.copytree(SDLC / 'hooks', package / 'hooks')
            env = {k: v for k, v in os.environ.items() if k not in ('CLAUDE_PLUGIN_ROOT', 'CONDITOR_BOOTSTRAP')}
            out = subprocess.run([str(package / 'hooks/session-start')], capture_output=True, text=True, check=True,
                                 env={**env, 'CONDITOR_BOOTSTRAP': 'on', 'CURSOR_PLUGIN_ROOT': str(package)}, input='').stdout
            self.assertIn('a "b" \\c', json.loads(out)['additional_context'])

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_opencode_parts_have_their_own_ids_and_string_content_is_kept(self):
        script = """
const m = await import(process.argv[1]);
const v1 = await m.ConditorPlugin({});
const o = { messages: [
  { info: { role: 'user' }, parts: [{ id: 'prt_1', sessionID: 's', messageID: 'm', type: 'file', url: 'x' }] },
  { info: { role: 'user' }, parts: [{ id: 'prt_2', sessionID: 's', messageID: 'n', type: 'text', text: 'go' }] }] };
await v1['experimental.chat.messages.transform']({}, o);
const hooks = {};
await m.default.setup({ session: { hook: async (n, f) => { hooks[n] = f; } } });
const e = { messages: [{ role: 'user', content: 'hi' }, { role: 'assistant', content: 'ok' }, { role: 'user', content: 'go on' }] };
await hooks.context(e);
console.log(JSON.stringify([o.messages.flatMap((x) => x.parts.map((p) => [p.id, p.type, 'url' in p])),
  e.messages.length, e.messages.map((x) => Array.isArray(x.content) ? x.content.map((p) => p.text.split('\\n')[0]) : x.content)]));
"""
        out = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'opencode/plugin.js')],
                             capture_output=True, text=True, check=True, env={**os.environ, 'CONDITOR_BOOTSTRAP': 'on'}).stdout
        parts, count, contents = json.loads(out)
        self.assertEqual(parts, [['prt_1_conditor-session', 'text', False], ['prt_1', 'file', True],
                                 ['prt_2', 'text', False], ['prt_2_conditor-turn', 'text', False]])
        self.assertEqual(count, 3)
        self.assertEqual(contents, [['<conditor-session>', 'hi'], 'ok', ['go on', '<conditor-turn>']])

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_pi_extension_adds_the_reminder_from_the_second_message(self):
        script = """
const m = await import(process.argv[1]);
let handler;
m.default({ on: (_name, f) => { handler = f; } });
const user = (text) => ({ role: 'user', content: [{ type: 'text', text }] });
const tags = async (messages) => (await handler({ messages })).messages.map((x) => x.content[0]?.text.split('\\n')[0]);
console.log(JSON.stringify([await tags([user('hi')]), await tags([user('hi'), { role: 'assistant', content: [] }, user('go on')])]));
"""
        run = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'pi/extension.ts')],
                             capture_output=True, text=True, env={**os.environ, 'CONDITOR_BOOTSTRAP': 'on'})
        if 'ERR_UNKNOWN_FILE_EXTENSION' in run.stderr:
            self.skipTest('this node does not run TypeScript')
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), [
            ['<conditor-session>', 'hi'],
            ['<conditor-session>', 'hi', None, 'go on', '<conditor-turn>']])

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
        env = {**os.environ, 'CONDITOR_BOOTSTRAP': 'on'}
        out = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'opencode/plugin.js')],
                             capture_output=True, text=True, check=True, env=env).stdout
        self.assertEqual(json.loads(out), [2, '<conditor-session>', 1, 2, '<conditor-turn>'])

    @unittest.skipUnless(shutil.which('node'), 'node is not installed')
    def test_opencode_plugin_follows_the_marker_on_each_request(self):
        script = """
const [plugin, dir] = process.argv.slice(1);
const fs = await import('fs');
const m = await import(plugin);
const hooks = await m.ConditorPlugin({ directory: dir });
const transform = hooks['experimental.chat.messages.transform'];
const request = () => ({ messages: [
  { info: { role: 'user' }, parts: [{ type: 'text', text: 'hi' }] },
  { info: { role: 'assistant' }, parts: [] },
  { info: { role: 'user' }, parts: [{ type: 'text', text: 'go on' }] }] });
const tags = (o) => o.messages.flatMap((x) => x.parts.map((p) => p.text.split('\\n')[0]));
const before = request(); await transform({}, before);
fs.writeFileSync(dir + '/.conditor.md', 'process: on\\n');
const after = request(); await transform({}, after);
console.log(JSON.stringify([tags(before), tags(after)]));
"""
        env = {k: v for k, v in os.environ.items() if k != 'CONDITOR_BOOTSTRAP'}
        with tempfile.TemporaryDirectory() as tmp:
            out = subprocess.run(['node', '--input-type=module', '-e', script, str(SDLC / 'opencode/plugin.js'), tmp],
                                 capture_output=True, text=True, check=True, env=env).stdout
        before, after = json.loads(out)
        self.assertEqual(before, ['<conditor-dormant>', 'hi', 'go on'])
        self.assertEqual(after, ['<conditor-session>', 'hi', 'go on', '<conditor-turn>'])


if __name__ == '__main__':
    unittest.main()
