#!/usr/bin/env python3
"""Check a finished session against its work record: did each route step load its skill?

  python3 audit-session.py [SESSION...] [--record FILE] [--verbose | --json | --markdown | --write]

Without SESSION it checks the latest session of the current folder. SESSION is one of these; give several, in order, when the work spans sessions:
  - a Claude Code transcript (.jsonl) or session id (its subagent transcripts are read too)
  - an OpenCode session id (ses_...), read from its database, delegates included
  - a log of `opencode run --format json`, one file per turn
Without --record, the script uses a file the session edited that has a "Route:" line.

It reports, for each step: whether its skill loaded before the edits that belong to it,
whether its "## Expertise by step" line matches the skills loaded, and where the agent
stopped and whether the user answered. "unknown" means the session holds no evidence.

--markdown prints the audit as a section for a pull request; --write puts that section in
the work record, in place of an earlier one. Nothing else is written. It calls no model and needs Python 3.9 or later. The output holds skill names,
step names, file paths and counts, never message, command or tool-result text.
"""
import argparse
import json
import os
import re
import shlex
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parents[2]  # scripts -> system -> skills -> plugin
BUILD_STEPS = ('implement', 'fix')
# Steps that write documents: product code edited in them belongs to a later step.
BEFORE_CODE = ('intake', 'define', 'plan', 'analyze', 'design')
NO_EXPERTISE = ('intake', 'release')
SKILL_FILE = re.compile(r'skills/([a-z0-9][a-z0-9-]*)/SKILL\.md')
NAME = re.compile(r'[a-z0-9][a-z0-9-]*')
SHOWN_PATH = re.compile(r'[\w./~${}@+-]{1,300}')
LIST_LIMIT = 12


class AuditError(Exception):
    """A problem the user can fix; printed as one line."""


# --- What the plugin defines: steps, stop kinds, and which skills are not expertise ---

def load_model():
    try:
        data = json.loads((HERE.parent / 'references/work-types.json').read_text(encoding='utf-8'))
        # Work type -> the steps its route runs in full.
        full = {w['id']: {s['activity'] for s in w['route'] if s.get('depth') == 'full'} for w in data['work_types']}
        return data['stops'], full
    except (OSError, ValueError, KeyError) as err:
        raise AuditError(f'cannot read work-types.json next to this script ({type(err).__name__})')


def installed_skills():
    """Skill name -> kind, for this plugin and the ones installed next to it."""
    versioned = re.match(r'\d+\.', PLUGIN.name)
    base, pattern = (PLUGIN.parents[1], '*/*/skills/*/SKILL.md') if versioned else (PLUGIN.parent, '*/skills/*/SKILL.md')
    kinds = {}
    for file in base.glob(pattern):
        kind = ''
        try:
            with file.open(encoding='utf-8', errors='replace') as lines:
                for number, line in enumerate(lines):
                    if number and line.startswith('---'):
                        break
                    if line.startswith('  kind:'):
                        kind = line.split(':', 1)[1].strip()
        except OSError:
            continue
        kinds[file.parent.name] = kind
    return kinds


# --- Reading a session into short events; message text is dropped here ---

class Events:
    """Events in time order: load, edit, stop and start, with who made them."""

    def __init__(self):
        self.items = []
        self.client = None
        self.malformed = 0
        self.delegates = set()
        self.turns_open = False
        self.folder = ''
        self._clock = 0.0

    def add(self, kind, when=None, who='main', **data):
        self._clock = when if when is not None else self._clock
        event = {'kind': kind, 'at': self._clock, 'n': len(self.items), 'who': who, 'ok': True, **data}
        self.items.append(event)
        return event

    def ordered(self):
        return sorted((e for e in self.items if e['ok']), key=lambda e: (e['at'], e['n']))


def shown(path, folder=''):
    if folder and path.startswith(folder.rstrip('/') + '/'):
        path = path[len(folder.rstrip('/')) + 1:]
    return path if SHOWN_PATH.fullmatch(path or '') else '(unnamed path)'


def counts_as_edit(path, folder):
    """Leave out scratch files and client state; anything inside the project counts."""
    if folder and path.startswith(folder.rstrip('/') + '/'):
        return True
    return not re.match(r'(/private)?/(tmp|var/folders|dev)/|&?\d*$|.*/\.claude/(projects|plans)/|\$\{?TMPDIR', path)


def shell_edits(command):
    """(paths written, True when a script in the command may have written others)."""
    maybe = bool(re.search(r"write_text|writeFile|\.write\(|open\([^)]*['\"][wa]b?['\"]|\bgit apply\b|\bpatch\b", command))
    # Drop here-document bodies: their text is content, not redirection.
    lines, out, end = command.split('\n'), [], None
    for line in lines:
        if end is not None:
            end = None if line.strip() == end else end
            continue
        out.append(line)
        opened = re.search(r"<<-?\s*(['\"\\]?)([A-Za-z_]\w*)", line)
        end = opened.group(2) if opened else None
    try:
        lexer = shlex.shlex(' ; '.join(out), posix=True, punctuation_chars=True)
        lexer.whitespace_split, lexer.commenters = True, ''
        words = list(lexer)
    except ValueError:
        return [], maybe or '>' in command
    paths, i = [], 0
    while i < len(words):
        word = words[i]
        if word in ('>', '>>', '&>', '&>>', '>|') and i + 1 < len(words):
            paths.append(words[i + 1])
            i += 1
        elif word in ('tee', 'sed'):
            j = i + 1
            while j < len(words) and not re.fullmatch(r'[;|&<>()]+', words[j]):
                j += 1
            args = words[i + 1:j]
            files = [a for a in args if not a.startswith('-') and a]
            if word == 'tee':
                paths += files
            elif any(re.match(r'-[a-zA-Z]*i|--in-place', a) for a in args) and files:
                paths.append(files[-1])
            i = j - 1
        i += 1
    return paths, maybe


def skills_read(command, written):
    """(skills whose SKILL.md the command prints, True when it reads one this cannot name)."""
    if 'SKILL.md' not in command or not re.search(r'\b(cat|sed|head|less|more)\b', command):
        return [], False
    names = [s for s in SKILL_FILE.findall(command) if not any(f'skills/{s}/SKILL.md' in w for w in written)]
    names += re.findall(r'\bcd \S*/skills/([a-z0-9-]+)/?["\']?\s*(?:&&|;)[^&;|]*?\b(?:cat|sed|head|less|more)\b[^&;|]*SKILL\.md', command)
    named = len(SKILL_FILE.findall(command))
    return list(dict.fromkeys(names)), command.count('SKILL.md') > named


def read_tool(events, name, args, when, who, folder):
    """Turn one tool call of either client into events; returns them so a failure can undo them."""
    name, made = (name or '').lower(), []
    if folder and who == 'main':
        events.folder = events.folder or folder
    if not isinstance(args, dict):
        return made
    path = next((args[k] for k in ('file_path', 'filePath', 'notebook_path', 'path') if isinstance(args.get(k), str)), '')
    if name == 'skill':
        skill = args.get('skill') or args.get('id') or args.get('name')
        skill = skill.split(':')[-1] if isinstance(skill, str) else ''
        if NAME.fullmatch(skill):
            made.append(events.add('load', when, who, skill=skill))
    elif name in ('write', 'edit', 'multiedit', 'notebookedit', 'patch', 'apply_patch'):
        if not path or counts_as_edit(path, folder):
            made.append(events.add('edit', when, who, path=path, sure=True))
    elif name == 'read' and SKILL_FILE.search(path):
        made.append(events.add('load', when, who, skill=SKILL_FILE.search(path).group(1)))
    elif name in ('bash', 'shell') and isinstance(args.get('command'), str):
        command = args['command']
        written, maybe = shell_edits(command)
        names, unclear = skills_read(command, written)
        made += [events.add('load', when, who, skill=skill) for skill in names]
        if unclear:
            # Such as a loop over $name/SKILL.md: keep only the words that could be skill names.
            made.append(events.add('maybe', when, who, words=set(NAME.findall(command))))
        for target in written:
            if counts_as_edit(target, folder):
                made.append(events.add('edit', when, who, path=target, sure=True))
        if maybe:
            made.append(events.add('edit', when, who, path='', sure=False))
    elif name in ('askuserquestion', 'question') and who == 'main':
        made.append(events.add('stop', when, who, answered='yes'))
    return made


def json_lines(path, events):
    try:
        with open(path, encoding='utf-8', errors='replace') as lines:
            for line in lines:
                if not line.strip():
                    continue
                try:
                    entry = json.loads(line)
                except ValueError:
                    events.malformed += 1
                    continue
                if isinstance(entry, dict):
                    yield entry
                else:
                    events.malformed += 1
    except OSError as err:
        raise AuditError(f'cannot read {path}: {err.strerror}')


def seconds(stamp):
    try:
        return datetime.fromisoformat(stamp.replace('Z', '+00:00')).timestamp()
    except (AttributeError, ValueError):
        return None


def read_claude(path, events, who='main'):
    seen, calls, waiting, last_when = set(), {}, False, None
    for entry in json_lines(path, events):
        if entry.get('type') not in ('user', 'assistant') or (who == 'main' and entry.get('isSidechain')):
            continue
        if entry.get('uuid') in seen:
            continue
        if entry.get('uuid'):
            seen.add(entry['uuid'])
        message = entry.get('message') if isinstance(entry.get('message'), dict) else {}
        content, when = message.get('content'), seconds(entry.get('timestamp'))
        last_when = when if when is not None else last_when
        folder = entry.get('cwd') if isinstance(entry.get('cwd'), str) else ''
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        if entry['type'] == 'assistant':
            used = [b for b in blocks if b.get('type') == 'tool_use']
            for block in used:
                calls[block.get('id')] = (block.get('name'),
                                          read_tool(events, block.get('name'), block.get('input'), when, who, folder))
            waiting = not used and message.get('stop_reason') != 'tool_use'
            continue
        results = [b for b in blocks if b.get('type') == 'tool_result']
        for block in results:
            name, made = calls.pop(block.get('tool_use_id'), (None, []))
            if block.get('is_error'):
                for event in made:
                    if event['kind'] == 'stop':
                        event['answered'] = 'no'
                    else:
                        event['ok'] = False
        if results:
            waiting = False
            continue
        text = content if isinstance(content, str) else ' '.join(str(b.get('text', '')) for b in blocks)
        if entry.get('isMeta'):
            # The skill text a typed /command puts in the conversation, with no tool call.
            base = re.match(r'Base directory for this skill: \S*?/skills/([a-z0-9-]+)\s', text)
            if base and not entry.get('sourceToolUseID'):
                events.add('load', when, who, skill=base.group(1))
            continue
        if who != 'main' or entry.get('origin') or entry.get('isCompactSummary') \
                or text.startswith(('[Request interrupted', '<task-notification>', '<local-command')):
            continue
        if waiting or events.turns_open:
            events.add('stop', when, who, answered='yes')
            events.turns_open = waiting = False
        typed = re.search(r'<command-name>/(?:[\w-]+:)?([a-z0-9-]+)</command-name>', text)
        events.add('start', when, who)
        if typed:
            events.add('load', when, who, skill=typed.group(1), typed=True)
    if who == 'main' and waiting:
        events.turns_open = True
        events.last_when = last_when


def read_claude_session(path, events):
    read_claude(path, events)
    for file in sorted((path.parent / path.stem / 'subagents').glob('*.jsonl')):
        events.delegates.add(file.stem)
        read_claude(file, events, who=file.stem)


def read_opencode_log(path, events):
    """One turn of `opencode run --format json`; the log holds no user messages."""
    if events.turns_open:
        events.add('stop', None, answered='yes')
    events.turns_open = False
    for entry in json_lines(path, events):
        part = entry.get('part') if isinstance(entry.get('part'), dict) else {}
        stamp = entry.get('timestamp')
        when = stamp / 1000 if isinstance(stamp, (int, float)) else None
        if entry.get('type') == 'tool_use':
            state = part.get('state') if isinstance(part.get('state'), dict) else {}
            opencode_tool(events, part.get('tool'), state.get('input'), state.get('status'), when, 'main', '')
        elif entry.get('type') == 'step_finish':
            events.turns_open = part.get('reason') != 'tool-calls'


def opencode_tool(events, name, args, status, when, who, folder):
    if (name or '') in ('question',):
        for event in read_tool(events, name, args, when, who, folder):
            event['answered'] = 'yes' if status == 'completed' else 'no'
    elif status != 'error':
        read_tool(events, name, args, when, who, folder)


def opencode_database():
    data = os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share')
    return Path(os.environ.get('OPENCODE_DB') or Path(data) / 'opencode/opencode.db')


def read_opencode_session(session, events):
    path = opencode_database()
    if not path.is_file():
        raise AuditError(f'no OpenCode database at {path}; set OPENCODE_DB')
    # The tool output stays in the database: only names, inputs and states are read.
    messages = """
      SELECT m.type, m.time_created, m.id, CASE WHEN json_valid(m.data) THEN json_extract(m.data, '$.text') END
      FROM session_message m WHERE m.session_id = ? AND m.type IN ('user', 'assistant', 'idle') ORDER BY m.seq"""
    parts = """
      SELECT time_created, json_valid(data),
        CASE WHEN json_valid(data) THEN json_extract(data, '$.name') END,
        CASE WHEN json_valid(data) THEN json_extract(data, '$.state.input') END,
        CASE WHEN json_valid(data) THEN json_extract(data, '$.state.status') END
      FROM session_part WHERE message_id = ? AND type = 'tool' ORDER BY ordinal"""
    try:
        db = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)
        try:
            found = db.execute('SELECT directory FROM session_v2 WHERE id = ?', (session,)).fetchone()
            if not found:
                raise AuditError(f'no OpenCode session {session} in {path}')
            events.folder = events.folder or found[0] or ''
            family = [(session, 'main', found[0])]
            for parent, _, _ in family:  # grows while it runs, so nested delegates are included
                family += [(i, i, d) for i, d in
                           db.execute('SELECT id, directory FROM session_v2 WHERE parent_id = ? ORDER BY time_created', (parent,))]
            for sid, who, folder in family:
                if who != 'main':
                    events.delegates.add(who)
                waiting = False
                for kind, stamp, mid, text in db.execute(messages, (sid,)):
                    when = stamp / 1000
                    if kind == 'user' and who == 'main':
                        if waiting or events.turns_open:
                            events.add('stop', when, answered='yes')
                        waiting = events.turns_open = False
                        events.add('start', when)
                        typed = re.match(r'/(?:[\w-]+:)?([a-z0-9-]+)(?:\s|$)', text or '')
                        if typed:
                            # The client may or may not expand it, so this alone proves nothing.
                            events.add('typed', when, skill=typed.group(1))
                    elif kind == 'idle':
                        waiting = True
                    elif kind == 'assistant':
                        for at, valid, name, args, status in db.execute(parts, (mid,)):
                            if not valid:
                                events.malformed += 1
                                continue
                            try:
                                args = json.loads(args) if isinstance(args, str) else args
                            except ValueError:
                                args = None
                            opencode_tool(events, name, args, status, at / 1000, who, folder or '')
                if who == 'main' and waiting:
                    events.turns_open = True
        finally:
            db.close()
    except sqlite3.Error as err:
        raise AuditError(f'cannot read the OpenCode database ({type(err).__name__}); its layout may have changed')


def latest_session():
    """The newest session of the current folder, or of the nearest folder above that has one."""
    home = Path(os.environ.get('CLAUDE_CONFIG_DIR') or Path.home() / '.claude')
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        found = [(f.stat().st_mtime, str(f)) for f in
                 (home / 'projects' / re.sub('[^A-Za-z0-9]', '-', str(folder))).glob('*.jsonl')]
        if opencode_database().is_file():
            try:
                db = sqlite3.connect(opencode_database().resolve().as_uri() + '?mode=ro', uri=True)
                try:
                    found += [(at / 1000, sid) for at, sid in db.execute(
                        'SELECT MAX(m.time_created), s.id FROM session_v2 s JOIN session_message m ON m.session_id = s.id '
                        'WHERE s.directory = ? AND s.parent_id IS NULL GROUP BY s.id', (str(folder),))]
                finally:
                    db.close()
            except sqlite3.Error:
                pass  # An unreadable database leaves the Claude Code sessions.
        if found:
            return max(found)[1]
    raise AuditError('no session found for this folder; name one')


def client_of(path, events):
    for entry in json_lines(path, Events()):
        if 'sessionID' in entry and 'part' in entry:
            return 'opencode'
        if entry.get('type') in ('user', 'assistant') and 'message' in entry:
            return 'claude'
    raise AuditError(f'{path} holds no session events')


def read_session(arg, events):
    path = Path(arg).expanduser()
    if arg.startswith('ses_') and not path.exists():
        client = 'opencode'
        read_opencode_session(arg, events)
    else:
        if not path.is_file():
            home = Path(os.environ.get('CLAUDE_CONFIG_DIR') or Path.home() / '.claude')
            found = sorted(home.glob(f'projects/*/{arg}.jsonl')) if NAME.fullmatch(arg) else []
            if not found:
                raise AuditError(f'no session or transcript named {arg}')
            path = found[0]
        client = client_of(path, events)
        (read_claude_session if client == 'claude' else read_opencode_log)(path, events)
    events.client = client if events.client in (None, client) else 'mixed'


# --- Reading the work record ---

def has_route_line(lines):
    """A record carries its route line near the top; an example in a code block does not count."""
    fenced = False
    for number, line in enumerate(lines):
        if number > 40:
            return False
        fenced ^= line.lstrip().startswith('```')
        if not fenced and re.match(r'\s*Route:\s*[a-z]', line):
            return True
    return False


def find_record(events):
    """Files the session edited that hold a route line, first edited first."""
    found = []
    for event in events.ordered():
        path = os.path.join(events.folder, event.get('path') or '')
        if event['kind'] == 'edit' and path.endswith('.md') and path not in found:
            try:
                with open(path, encoding='utf-8', errors='replace') as text:
                    if has_route_line(text):
                        found.append(path)
            except OSError:
                pass
    return found


def listed_names(text):
    """The items of a comma list that are a name, without their reasons in parentheses."""
    while re.search(r'\([^()]*\)', text):
        text = re.sub(r'\([^()]*\)', ' ', text)
    items = [i.strip(' `*_.').split(':')[-1] for i in re.split(r'[,;]|\band\b', text)]
    return [i for i in items if NAME.fullmatch(i) and i not in ('none', 'nothing', 'skipped')]


def read_record(path, steps_known, types_known):
    try:
        text = Path(path).read_text(encoding='utf-8', errors='replace')
    except OSError as err:
        raise AuditError(f'cannot read the work record {path}: {err.strerror}')
    record = {'path': str(path), 'type': None, 'steps': [], 'marks': {}, 'done': set(), 'light': set(), 'expertise': None}
    line = re.search(r'(?m)^\s*Route:\s*([a-z-]+)[^\n—–]*[—–]\s*(.*)$', text)
    if line:
        record['type'] = line.group(1) if line.group(1) in types_known else 'unrecognised'
        for part in re.split(r'→|->', line.group(2)):
            step = next((w for w in NAME.findall(part) if w in steps_known), None)
            if not step:
                continue
            if step not in record['steps']:
                record['steps'].append(step)
            record['marks'][step] = 'done' if '✓' in part else 'current' if '▸' in part else 'open'
            if '✓' in part:
                record['done'].add(step)  # An epic names plan twice, and only the first may be done.
            if re.search(r'\(\s*checked', part):
                record['light'].add(step)
        # A route that returns to intake names it again at the end; that is not a second step.
        if '→ intake' in line.group(2) and record['steps'][:1] != ['intake']:
            record['steps'] = [s for s in record['steps'] if s != 'intake']
        elif record['steps'][:1] == ['intake'] and re.search(r'→\s*intake\s*$', line.group(2)):
            record['marks']['intake'] = 'done'
    section = re.search(r'(?ms)^##+ Expertise by step[^\n]*\n(.*?)(?=^##? |\Z)', text)
    if section:
        record['expertise'] = {}
        for item in re.finditer(r'(?m)^\s*[-*]\s*[`*]*(?:M\d+:\s*)?([a-z-]+)(?:\s*\(M\d+\))?[`*]*\s*[:—–]\s*(.*(?:\n[ \t]+(?![-*]\s).*)*)', section.group(1)):
            step, body = item.group(1), item.group(2).replace('\n', ' ').strip()
            if step not in steps_known:
                continue
            kept = re.split(r'(?i)\bnot loaded\b', body)[0]
            loaded = re.search(r'(?i)\bloaded\b:?(.*)', kept)
            entry = record['expertise'].setdefault(step, {'filled': False, 'loaded': []})
            entry['filled'] |= bool(re.search('[a-z]', body, re.I))
            entry['loaded'] += listed_names(loaded.group(1)) if loaded else []
    return record


# --- Comparing the two ---

def this_work(events, record, records, steps_known):
    """The events for this record, when the session went back to intake for other work."""
    items, parts, seen_step = events.ordered(), [[]], False
    for event in items:
        if event['kind'] == 'load' and event['who'] == 'main' and event['skill'] == 'intake' and seen_step:
            parts.append([])
        seen_step |= event['kind'] == 'load' and event['skill'] in steps_known
        parts[-1].append(event)
    if len(parts) == 1 or not record:
        return items, len(parts)
    full = lambda path: os.path.realpath(os.path.join(events.folder, path))
    edited = [{full(e['path']) for e in part if e['kind'] == 'edit' and e['path']} for part in parts]
    own, others = full(record['path']), {full(r) for r in records} - {full(record['path'])}
    first = next((i for i, files in enumerate(edited) if own in files), 0)
    last, known = first, set().union(*edited[:first + 1])
    for i in range(first + 1, len(parts)):
        # The same work reclassified edits its own record and opens no other one.
        if own not in edited[i] or (edited[i] & others) - known:
            break
        last = i
    return [e for part in parts[first:last + 1] for e in part], len(parts) - (last - first)


def audit(events, record, records, stop_kinds, full_steps, kinds):
    items, pieces = this_work(events, record, records, set(stop_kinds))
    at_end = items[-1:] == events.ordered()[-1:]
    steps_known = set(stop_kinds)
    route = record['steps'] if record else []
    loaded_steps, windows, before_any, early_code, stops = {}, {}, [], [], []
    current, typed_only, all_loads, loads_at = {'main': None}, set(), {}, {}
    ends, unclear = {}, []
    product = lambda p: not re.search(r'\.(md|mdx|txt)$|(^|/)(docs|prototypes?|\.scratch)/|(^|/)\.conditor\.md$|(^|/)\.gitignore$', p)
    for index, event in enumerate(items):
        who = event['who']
        current.setdefault(who, current['main'])
        if event['kind'] == 'typed':
            typed_only.add(event['skill'])
        elif event['kind'] == 'load':
            skill = event['skill']
            all_loads.setdefault(skill, index)
            if skill in steps_known:
                ends[current[who]] = index
                current[who] = skill
                loaded_steps.setdefault(skill, 'delegate' if who != 'main' else 'main')
                loads_at.setdefault(skill, index)
            elif kinds.get(skill) not in ('activity', 'workflow', 'system') and not event.get('typed'):
                windows.setdefault(current[who], {}).setdefault(skill, index)
            elif kinds.get(skill) in ('activity', 'workflow'):
                loaded_steps.setdefault(skill, 'main')
        elif event['kind'] == 'maybe':
            unclear.append((index, event['words']))
        elif event['kind'] == 'edit':
            if not loaded_steps and not event['path'].endswith('.conditor.md'):
                before_any.append(event)
            elif current[who] in BEFORE_CODE and event['sure'] and event['path'] and product(event['path']):
                early_code.append((current[who], shown(event['path'], events.folder)))
        elif event['kind'] == 'stop':
            if stops and stops[-1]['answered'] == 'no' and stops[-1]['step'] == current['main']:
                stops.pop()  # A question tool that failed and the same question then asked in text.
            stops.append({'step': current['main'], 'answered': event['answered'], 'at': index})
    if events.turns_open and at_end:
        stops.append({'step': current['main'], 'answered': 'waiting', 'at': len(items)})

    problems, unknown, steps = [], [], []
    sure = [e for e in before_any if e['sure']]
    if not any(e['kind'] == 'load' and e['skill'] in kinds or e['kind'] == 'load' and e['skill'] in steps_known for e in items):
        unknown.append('no plugin skill was loaded in this session')
    if sure:
        problems.append(f'{len(sure)} edit(s) before any activity loaded, first {shown(sure[0]["path"], events.folder)}')
    elif before_any:
        unknown.append('a script ran before any activity loaded and may have edited files')
    for step in dict.fromkeys(s for s, _ in early_code):
        files = list(dict.fromkeys(p for s, p in early_code if s == step))
        if not (record and record['type'] == 'spike'):
            problems.append(f'{step}: {len(files)} product file(s) edited before a build step loaded, first {files[0]}')

    positions = [route.index(s) for s in route if s in loads_at]
    first, last = (min(positions), max(positions)) if positions else (None, None)
    names = route or [s for s in loads_at]
    for position, step in enumerate(names):
        mark = record['marks'].get(step) if record else None
        if step in loads_at:
            state = 'loaded' if loaded_steps[step] == 'main' else 'loaded in a delegate'
        elif record and step in record['light']:
            state = 'light check'
            if step in full_steps.get(record['type'], ()):
                unknown.append(f'{step}: marked as a light check, but a {record["type"]} runs it in full (fine for a ticket)')
        elif step in typed_only:
            state = 'unknown'
            unknown.append(f'{step}: typed as a command, and the session shows no load')
        elif first is None or position < first:
            # An entry step can belong to an earlier session unless this one edited without it.
            state = 'unknown'
            unknown.append(f'{step}: no load here; it may have run in another session')
        elif position < last and 'whereami' in all_loads and step in record['done']:
            state = 'unknown'
            unknown.append(f'{step}: whereami counted it as done from work that already existed')
        elif position < last:
            state = 'skipped'
            problems.append(f'{step}: skill never loaded, although later steps ran')
        elif mark == 'done':
            state = 'unknown'
            unknown.append(f'{step}: marked done in the record, with no load in this session')
        else:
            state = 'not reached'

        entry = {'step': step, 'skill': state, 'mark': mark}
        own = [s for s in stops if s['step'] == step]
        entry['stops'] = [s['answered'] for s in own]
        ran = state.startswith('loaded')
        moved_on = ran and position < len(names) - 1 and any(loads_at.get(s, -1) > loads_at[step] for s in names[position + 1:])
        if moved_on and not own and stop_kinds[step] == 'check':
            problems.append(f'{step}: moved on without stopping for the user to check the work')
        elif moved_on and not own and stop_kinds[step] == 'ask':
            unknown.append(f'{step}: moved on without asking; fine only under a standing go-ahead')

        entry['expertise'] = 'unknown'
        here = windows.get(step, {})
        if ran and step not in NO_EXPERTISE and record and record['expertise'] is not None:
            line = record['expertise'].get(step)
            listed = list(dict.fromkeys(line['loaded'])) if line else []
            if not line or not line['filled']:
                entry['expertise'] = 'no line'
                problems.append(f'{step}: its expertise line is ' + ('empty' if line else 'missing')
                                + (f'; loaded {len(here)} skill(s): {", ".join(here)}' if here else ''))
            else:
                known = [n for n in listed if n in kinds or n in all_loads]
                # A listed skill counts when it loaded in this step or an earlier one.
                until = len(items) if step in current.values() else ends.get(step, len(items))
                absent = [n for n in known if n not in here and all_loads.get(n, len(items) + 1) > until
                          and kinds.get(n) not in ('activity', 'workflow', 'system')]
                vague = [n for n in absent if any(i <= until and n in words for i, words in unclear)]
                claimed = [n for n in absent if n not in vague]
                silent = [n for n in here if not any(n in x['loaded'] for x in record['expertise'].values())]
                if vague:
                    unknown.append(f'{step}: a command may have read {", ".join(vague)}, but its files cannot be told')
                entry.update(expertise='matches' if not claimed and not silent else 'differs',
                             listed_not_loaded=claimed, loaded_not_listed=silent,
                             unrecognised=len(listed) - len(known))
                if claimed:
                    problems.append(f'{step}: listed as loaded, but no load seen: {", ".join(claimed)}')
                if silent:
                    problems.append(f'{step}: loaded, but not listed as loaded: {", ".join(silent)}')
                if len(listed) > len(known):
                    unknown.append(f'{step}: {len(listed) - len(known)} listed name(s) match no installed skill')
        elif ran and step in NO_EXPERTISE:
            entry['expertise'] = 'not needed'
        elif not ran and state != 'unknown':
            entry['expertise'] = '-'
        entry['loaded_skills'] = list(here)
        steps.append(entry)

    if not record:
        unknown.append('no work record found, so the route and expertise lines were not checked (--record FILE)')
    else:
        if not route:
            unknown.append('the work record has no route line that names a step')
        if record['expertise'] is None:
            unknown.append('the work record has no "Expertise by step" section')
    if pieces > 1:
        unknown.append(f'{pieces - 1} other piece(s) of work went through intake in this session and were left out'
                       if record else f'the session holds {pieces} pieces of work; name one with --record')
    if events.malformed:
        unknown.append(f'{events.malformed} line(s) could not be read; the session may be cut off')
    return {'client': events.client, 'record': record and shown(record['path'], events.folder), 'type': record and record['type'],
            'delegates': len(events.delegates), 'steps': steps,
            'stops': [{'step': s['step'], 'answered': s['answered']} for s in stops],
            'problems': problems, 'unknown': unknown}


# --- Printing ---

def clip(lines, whole):
    if whole or len(lines) <= LIST_LIMIT:
        return lines
    return lines[:LIST_LIMIT] + [f'... {len(lines) - LIST_LIMIT} more (--verbose)']


def report(result, verbose):
    out = [f'Session: {result["client"]}, {len(result["stops"])} stop(s), {result["delegates"]} delegate(s)',
           f'Record:  {result["record"] or "none"}' + (f' ({result["type"]})' if result['type'] else '')]
    states = [s['skill'] for s in result['steps']]
    if verbose:
        rows = [('Step', 'Skill', 'Expertise', 'Stops', 'Skills loaded in the step')]
        rows += [(s['step'], s['skill'], s['expertise'], ', '.join(s['stops']) or '-', ', '.join(s['loaded_skills']) or '-')
                 for s in result['steps']]
        widths = [max(len(r[i]) for r in rows) for i in range(4)]
        out += [''] + ['  '.join([c.ljust(w) for c, w in zip(r, widths)] + [r[4]]) for r in rows]
    elif states:
        loaded = sum(s.startswith('loaded') for s in states)
        rest = [f'{states.count(s)} {s}' for s in ('light check', 'skipped', 'not reached', 'unknown') if s in states]
        out.append(f'Steps:   {", ".join([f"{loaded} of {len(states)} loaded"] + rest)}')
    if result['stops'] and not verbose:
        counts = {}
        for stop in result['stops']:
            key = f'{stop["step"] or "no activity"} {"answered" if stop["answered"] == "yes" else "waiting" if stop["answered"] == "waiting" else "not answered"}'
            counts[key] = counts.get(key, 0) + 1
        listed = [k + (f' x{n}' if n > 1 else '') for k, n in counts.items()]
        out.append(f'Stops:   {", ".join(clip(listed, False))}')
    for title, lines in (('Problems', result['problems']), ('Unknown', result['unknown'])):
        out += ['', f'{title}: {len(lines) or "none"}'] + [f'  - {line}' for line in clip(lines, verbose)]
    return '\n'.join(out)


SECTION = '## Session audit'


def markdown(result):
    """The audit as one section of a work record or pull request."""
    answers = {'yes': 'answered', 'no': 'not answered', 'waiting': 'waiting'}
    out = [SECTION, '', 'Written by `audit-session.py` from the session itself, not by the agent. '
           f'Client: {result["client"]}. Stops: {len(result["stops"])}. Delegates: {result["delegates"]}.', '']
    if result['steps']:
        out += ['| Step | Skill | Expertise line | Stops |', '| --- | --- | --- | --- |']
        out += [f'| {s["step"]} | {s["skill"]} | {s["expertise"]} | {", ".join(answers[a] for a in s["stops"]) or "-"} |'
                for s in result['steps']] + ['']
    for title, lines in (('Problems', result['problems']), ('Unknown', result['unknown'])):
        out += [f'**{title}:** {len(lines) or "none"}', ''] + ([f'- {line}' for line in lines] + [''] if lines else [])
    return '\n'.join(out)


def write_section(path, section):
    """Put the section at the end of the record, or in place of the one already there."""
    try:
        text = Path(path).read_text(encoding='utf-8')
        old = re.search(rf'(?ms)^{SECTION}[ \t]*\n.*?(?=^## |\Z)', text)
        if old:
            rest = text[old.end():]
            text = text[:old.start()] + section + ('\n' + rest if rest else '')
        else:
            text = text.rstrip('\n') + '\n\n' + section
        Path(path).write_text(text, encoding='utf-8')
    except (OSError, UnicodeError) as err:
        raise AuditError(f'cannot update the work record {path} ({type(err).__name__})')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('session', nargs='*', help='transcript, run log or session id; several in order; default: the latest')
    parser.add_argument('--record', help='the work record file')
    form = parser.add_mutually_exclusive_group()
    form.add_argument('--verbose', action='store_true', help='show every step')
    form.add_argument('--json', action='store_true', help='print JSON for tools')
    form.add_argument('--markdown', action='store_true', help='print a section for a pull request')
    form.add_argument('--write', action='store_true', help='put that section in the work record')
    args = parser.parse_args()
    try:
        stop_kinds, full_steps = load_model()
        kinds, events = installed_skills(), Events()
        for session in args.session or [latest_session()]:
            read_session(session, events)
        edited = find_record(events)
        found = [args.record] if args.record else edited
        if args.write and len(found) != 1:
            raise AuditError(f'{len(found) or "no"} work records found in the session; name one with --record')
        record = read_record(found[0], set(stop_kinds), full_steps) if found else None
        result = audit(events, record, edited, stop_kinds, full_steps, kinds)
        if len(found) > 1:
            result['unknown'].append(f'{len(found)} work records edited; checked the first (--record FILE for another)')
        if args.write:
            write_section(found[0], markdown(result))
    except AuditError as err:
        print(f'audit-session: {err}', file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=1))
    elif args.markdown:
        print(markdown(result), end='')
    else:
        print(report(result, args.verbose))
        if args.write:
            print(f'\nWritten to {shown(found[0], events.folder)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
