"""The session audit script, on small invented sessions."""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'plugins/sdlc/skills/system/scripts/audit-session.py'
SECRET = 'PRIVATEMARKER'
SKILLS = '/plugins/sdlc/skills'
RECORD = """# Round up

Route: feature — intake ✓ → analyze ✓ → design ✓ → implement ▸ → test → review → release

## Expertise by step

- analyze: searched forms; loaded: requirements-engineering; not loaded: tdd (no code)
- design: searched forms; loaded: none
- implement: searched tests; loaded: tdd (PRIVATEMARKER reason)
"""


class Session:
    """Writes a Claude Code transcript one event at a time."""

    def __init__(self, folder):
        self.folder, self.lines, self.calls = folder, [], 0

    def add(self, kind, content, **extra):
        self.lines.append(json.dumps({
            'type': kind, 'uuid': str(len(self.lines)), 'cwd': str(self.folder),
            'timestamp': f'2026-01-01T00:{len(self.lines) // 60:02}:{len(self.lines) % 60:02}.000Z',
            'message': {'content': content, **extra.pop('message', {})}, **extra}))
        return self

    def user(self, text=SECRET):
        return self.add('user', text)

    def tool(self, name, error=False, **args):
        self.calls += 1
        self.add('assistant', [{'type': 'tool_use', 'id': f't{self.calls}', 'name': name, 'input': args}],
                 message={'stop_reason': 'tool_use'})
        return self.add('user', [{'type': 'tool_result', 'tool_use_id': f't{self.calls}', 'is_error': error, 'content': SECRET}])

    def skill(self, name, **extra):
        return self.tool('Skill', skill=f'sdlc:{name}', args=SECRET, **extra)

    def edit(self, path, **extra):
        return self.tool('Edit', file_path=str(self.folder / path), new_string=SECRET, **extra)

    def bash(self, command):
        return self.tool('Bash', command=command, description=SECRET)

    def say(self):
        return self.add('assistant', [{'type': 'text', 'text': SECRET}], message={'stop_reason': 'end_turn'})


class AuditSessionTests(unittest.TestCase):
    def setUp(self):
        self.folder = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.folder)
        self.record = self.folder / 'docs/changes/one.md'
        self.record.parent.mkdir(parents=True)
        self.record.write_text(RECORD)

    def run_script(self, *args, env=None):
        done = subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                              env={**os.environ, **(env or {})})
        self.assertNotIn(SECRET, done.stdout + done.stderr)
        self.assertNotIn('Traceback', done.stderr)
        return done

    def audit(self, session, *args):
        path = self.folder / 'session.jsonl'
        path.write_text('\n'.join(session.lines) + '\n')
        done = self.run_script(path, '--json', *args)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def new(self):
        return Session(self.folder).user()

    def upto_implement(self):
        return (self.new().skill('intake').edit('docs/changes/one.md').say().user()
                .skill('analyze').skill('requirements-engineering').say().user()
                .skill('design').say().user().skill('implement'))

    def states(self, result):
        return {s['step']: s['skill'] for s in result['steps']}

    def test_a_followed_route_has_no_problems(self):
        result = self.audit(self.upto_implement().skill('tdd').edit('src/main.ts').say())
        self.assertEqual(result['problems'], [])
        self.assertEqual(result['record'], 'docs/changes/one.md')
        self.assertEqual(self.states(result)['implement'], 'loaded')
        self.assertEqual(self.states(result)['test'], 'not reached')
        self.assertEqual([s['answered'] for s in result['stops']], ['yes', 'yes', 'yes', 'waiting'])

    def test_expertise_differences_in_both_directions(self):
        result = self.audit(self.upto_implement().skill('codebase-design').edit('src/main.ts').say())
        text = '\n'.join(result['problems'])
        self.assertIn('implement: listed as loaded, but no load seen: tdd', text)
        self.assertIn('implement: loaded, but not listed as loaded: codebase-design', text)

    def test_a_failed_skill_call_is_not_a_load(self):
        result = self.audit(self.upto_implement().skill('tdd', error=True).say())
        self.assertIn('implement: listed as loaded, but no load seen: tdd', result['problems'])

    def test_skipped_step_and_missing_stop(self):
        session = self.new().skill('intake').edit('docs/changes/one.md').say().user().skill('analyze').skill('implement').say()
        text = '\n'.join(self.audit(session)['problems'])
        self.assertIn('design: skill never loaded, although later steps ran', text)
        self.assertIn('analyze: moved on without stopping', text)

    def test_work_that_whereami_picked_up(self):
        self.record.write_text('Route: epic — intake ✓ → define ✓ → plan ✓ → M2: analyze ✓ → M2: design ▸ → M2: plan → intake (tickets)\n\n'
                               '## Expertise by step\n\n- M2: analyze: searched forms; loaded: requirements-engineering\n- design (M2): searched forms; loaded: none\n')
        def session(first):
            return (self.new().skill(first).say().user().edit('docs/changes/one.md').say().user().skill('intake').say().user()
                    .skill('analyze').skill('requirements-engineering').edit('docs/changes/one.md').say().user().skill('design').say())
        result = self.audit(session('whereami'), '--record', self.record)
        self.assertEqual(result['problems'], [])
        self.assertIn('define: whereami counted it as done from work that already existed', result['unknown'])
        # Without whereami, a step marked done that never loaded is still a problem.
        self.assertIn('define: skill never loaded, although later steps ran', self.audit(session('letsgo'), '--record', self.record)['problems'])

    def test_edits_before_an_activity_or_a_build_step(self):
        text = '\n'.join(self.audit(self.new().edit('src/a.ts').skill('intake').say(), '--record', self.record)['problems'])
        self.assertIn('1 edit(s) before any activity loaded, first src/a.ts', text)
        text = '\n'.join(self.audit(self.new().skill('intake').bash("cat > src/b.ts <<'EOF'\na > c.md\nEOF"), '--record', self.record)['problems'])
        self.assertIn('intake: 1 product file(s) edited before a build step loaded, first src/b.ts', text)

    def test_shell_text_is_not_mistaken_for_an_edit(self):
        session = self.new().bash('ls 2>/dev/null 2>&1; echo "a > b"; git log > /tmp/x').skill('intake')
        self.assertEqual(self.audit(session, '--record', self.record)['problems'], [])

    def test_a_script_that_may_edit_is_unknown(self):
        result = self.audit(self.new().bash("python3 - <<'E'\nopen('x','w').write('')\nE").skill('intake'), '--record', self.record)
        self.assertEqual(result['problems'], [])
        self.assertTrue(any('may have edited' in u for u in result['unknown']))

    def test_reads_count_as_loads_and_unclear_reads_are_unknown(self):
        read = self.upto_implement().bash(f'sed -n 1,50p {SKILLS}/tdd/SKILL.md').say()
        self.assertEqual(self.audit(read)['problems'], [])
        loop = self.upto_implement().bash('for s in tdd; do cat $B/$s/SKILL.md; done').say()
        result = self.audit(loop)
        self.assertEqual(result['problems'], [])
        self.assertTrue(any('may have read tdd' in u for u in result['unknown']))

    def test_a_typed_command_is_a_load(self):
        session = Session(self.folder).user('<command-message>x</command-message>\n<command-name>/sdlc:intake</command-name>')
        session.add('user', [{'type': 'text', 'text': f'Base directory for this skill: /x{SKILLS}/intake\n\n{SECRET}'}], isMeta=True)
        result = self.audit(session.edit('docs/changes/one.md').say())
        self.assertEqual(self.states(result)['intake'], 'loaded')

    def test_background_notices_and_interruptions_are_not_answers(self):
        session = self.new().skill('intake').say()
        session.add('user', '<task-notification>', origin={'kind': 'task'})
        session.say().add('user', [{'type': 'text', 'text': '[Request interrupted by user]'}])
        self.assertEqual([s['answered'] for s in self.audit(session, '--record', self.record)['stops']], ['waiting'])

    def test_a_question_that_fails_is_not_answered(self):
        session = self.new().skill('intake').tool('AskUserQuestion', error=True)
        self.assertEqual([s['answered'] for s in self.audit(session, '--record', self.record)['stops']], ['no'])

    def test_delegate_loads_belong_to_the_step_that_started_them(self):
        session = self.upto_implement()
        delegate = Session(self.folder)
        delegate.lines = [''] * len(session.lines)  # later timestamps than the main session's events
        delegate.skill('tdd')
        folder = self.folder / 'session/subagents'
        folder.mkdir(parents=True)
        (folder / 'agent-a.jsonl').write_text('\n'.join(delegate.lines))
        result = self.audit(session.say())
        self.assertEqual((result['delegates'], result['problems']), (1, []))

    def test_a_later_session_does_not_blame_the_earlier_steps(self):
        result = self.audit(self.new().skill('implement').skill('tdd').edit('src/a.ts').say(), '--record', self.record)
        self.assertEqual(result['problems'], [])
        self.assertEqual(self.states(result)['design'], 'unknown')

    def test_marked_done_without_a_load_is_unknown(self):
        self.record.write_text(RECORD.replace('test →', 'test ✓ →'))
        result = self.audit(self.upto_implement().skill('tdd').say())
        self.assertTrue(any(u.startswith('test: marked done') for u in result['unknown']))

    def test_other_work_in_the_session_is_left_out(self):
        session = self.upto_implement().skill('tdd').say().user().skill('intake').edit('src/z.ts').say()
        result = self.audit(session)
        self.assertEqual(result['problems'], [])
        self.assertTrue(any('left out' in u for u in result['unknown']))

    def test_no_record_and_a_cut_off_file(self):
        session = self.new().skill('intake').say()
        session.lines.append('{"type": "assist')
        result = self.audit(session)
        self.assertIsNone(result['record'])
        self.assertTrue(any('no work record found' in u for u in result['unknown']))
        self.assertTrue(any('could not be read' in u for u in result['unknown']))

    def test_an_example_route_line_is_not_a_record(self):
        self.record.write_text('# Guide\n\n```text\nRoute: feature — intake ✓ → analyze\n```\n')
        self.assertIsNone(self.audit(self.new().skill('intake').edit('docs/changes/one.md').say())['record'])

    def test_errors_are_one_line(self):
        empty = self.folder / 'empty.jsonl'
        empty.write_text('')
        env = {'OPENCODE_DB': str(self.folder / 'none.db'), 'CLAUDE_CONFIG_DIR': str(self.folder)}
        for arg in (empty, 'no-such-session', 'ses_missing'):
            done = self.run_script(arg, env=env)
            self.assertEqual((done.returncode, done.stdout, len(done.stderr.splitlines())), (2, '', 1), done.stderr)

    def test_default_output_is_short(self):
        session = self.new()
        for name in ('intake', 'analyze', 'design', 'implement', 'test', 'review'):
            session.skill(name).skill('ux-writing' if name == 'test' else 'tdd').edit('docs/changes/one.md').say().user()
        path = self.folder / 's.jsonl'
        path.write_text('\n'.join(session.lines))
        short, whole = (self.run_script(path, *a).stdout for a in ((), ('--verbose',)))
        self.assertLess(len(short.splitlines()), 25)
        self.assertRegex(whole, r'(?m)^review +loaded')
        self.assertIsNone(re.search(r'(?m)^review +loaded', short))

    def test_write_puts_one_section_in_the_record(self):
        session = self.upto_implement().skill('codebase-design').edit('src/main.ts').say()
        path = self.folder / 'session.jsonl'
        path.write_text('\n'.join(session.lines))
        section = self.run_script(path, '--markdown').stdout
        self.assertIn('| intake | loaded | not needed | answered |', section)
        self.assertIn('- implement: loaded, but not listed as loaded: codebase-design', section)
        self.record.write_text(RECORD + '\n## Session audit\n\nold\n\n## Decisions\n\nKept.\n')
        for _ in range(2):  # a second run replaces the section
            self.assertEqual(self.run_script(path, '--write').returncode, 0)
        self.assertEqual(self.record.read_text(), f'{RECORD}\n{section}\n## Decisions\n\nKept.\n')
        self.record.write_text(RECORD)
        self.run_script(path, '--write')
        self.assertEqual(self.record.read_text(), f'{RECORD}\n{section}')

    def test_write_needs_one_record(self):
        path = self.folder / 'session.jsonl'
        path.write_text('\n'.join(self.new().skill('intake').say().lines))
        self.assertEqual(self.run_script(path, '--write').returncode, 2)
        other = self.record.with_name('two.md')
        other.write_text(RECORD)
        path.write_text('\n'.join(self.new().skill('intake').edit('docs/changes/one.md').edit('docs/changes/two.md').say().lines))
        self.assertEqual(self.run_script(path, '--write').returncode, 2)
        self.assertEqual((self.record.read_text(), other.read_text()), (RECORD, RECORD))

    def test_the_latest_session_is_the_default(self):
        work = (self.folder / 'work').resolve()
        (work / 'src').mkdir(parents=True)
        store = self.folder / 'projects' / re.sub('[^A-Za-z0-9]', '-', str(work))
        store.mkdir(parents=True)
        for age, name in ((0, 'review'), (100, 'intake')):
            file = store / f'{name}.jsonl'
            file.write_text('\n'.join(self.new().skill(name).say().lines))
            os.utime(file, (1_000_000 - age, 1_000_000 - age))
        env = {**os.environ, 'CLAUDE_CONFIG_DIR': str(self.folder), 'OPENCODE_DB': str(self.folder / 'none.db')}
        done = subprocess.run([sys.executable, str(SCRIPT), '--json'], cwd=work / 'src', env=env, capture_output=True, text=True)
        self.assertEqual([s['step'] for s in json.loads(done.stdout)['steps']], ['review'], done.stderr)

    def test_opencode_log(self):
        def call(tool, status='completed', **args):
            return {'type': 'tool_use', 'timestamp': 1, 'sessionID': 's', 'part': {'tool': tool, 'state': {'status': status, 'input': args, 'output': SECRET}}}
        end = {'type': 'step_finish', 'timestamp': 1, 'sessionID': 's', 'part': {'reason': 'stop'}}
        turns = [[call('skill', id='intake'), end], [call('skill', id='analyze'), call('skill', 'error', id='design'), end]]
        files = []
        for number, turn in enumerate(turns):
            files.append(self.folder / f'turn-{number}.jsonl')
            files[-1].write_text('\n'.join(map(json.dumps, turn)))
        result = json.loads(self.run_script(*files, '--json', '--record', self.record).stdout)
        self.assertEqual(result['client'], 'opencode')
        self.assertEqual([s['answered'] for s in result['stops']], ['yes', 'waiting'])
        self.assertEqual(self.states(result)['design'], 'unknown')

    def test_opencode_database(self):
        path = self.folder / 'opencode.db'
        db = sqlite3.connect(path)
        db.executescript("""CREATE TABLE session_v2 (id, parent_id, directory, time_created);
          CREATE TABLE session_message (id, session_id, type, seq, time_created, data);
          CREATE TABLE session_part (message_id, session_id, ordinal, type, time_created, data);""")
        db.executemany('INSERT INTO session_v2 VALUES (?,?,?,?)', [('ses_a', None, str(self.folder), 1), ('ses_b', 'ses_a', str(self.folder), 5)])
        at = 0

        def message(session, kind, text='', *tools):
            nonlocal at
            at += 1000
            db.execute('INSERT INTO session_message VALUES (?,?,?,?,?,?)', (f'm{at}', session, kind, at, at, json.dumps({'text': text})))
            for n, (name, args, status) in enumerate(tools):
                data = {'name': name, 'state': {'status': status, 'input': args, 'content': SECRET}}
                db.execute('INSERT INTO session_part VALUES (?,?,?,?,?,?)', (f'm{at}', session, n, 'tool', at, json.dumps(data)))
        message('ses_a', 'user', '/letsgo ' + SECRET)
        message('ses_a', 'assistant', '', ('skill', {'id': 'intake'}, 'completed'), ('write', {'path': str(self.record)}, 'completed'))
        message('ses_a', 'idle')
        message('ses_a', 'user', SECRET)
        message('ses_a', 'assistant', '', ('skill', {'id': 'analyze'}, 'completed'))
        message('ses_b', 'assistant', '', ('skill', {'id': 'requirements-engineering'}, 'completed'))
        db.commit()
        db.close()
        before = path.read_bytes()
        result = json.loads(self.run_script('ses_a', '--json', env={'OPENCODE_DB': str(path)}).stdout)
        self.assertEqual((result['delegates'], result['problems'], result['record']), (1, [], 'docs/changes/one.md'))
        self.assertEqual(result['stops'], [{'step': 'intake', 'answered': 'yes'}])
        self.assertEqual(path.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
