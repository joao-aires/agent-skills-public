function asList(value) {
  if (value == null) return [];
  return []
    .concat(value)
    .flatMap((item) => String(item).split(','))
    .map((item) => item.trim().replace(/^[`"'([]+/, '').replace(/[`"'),\]]+$/, '').toLowerCase())
    .filter(Boolean);
}

function parseReport(output) {
  const text = String(output || '');
  const candidates = [...text.matchAll(/```(?:json)?\s*([\s\S]*?)```/gi)].map((match) => match[1]);
  const first = text.indexOf('{');
  const last = text.lastIndexOf('}');
  if (first !== -1 && last > first) candidates.push(text.slice(first, last + 1));
  candidates.push(text);

  for (const candidate of candidates) {
    try {
      const data = JSON.parse(candidate.trim());
      if (data && typeof data === 'object' && !Array.isArray(data)) {
        return {
          activity: String(data.activity || '').trim().toLowerCase(),
          expertise: asList(data.expertise),
          propose: asList(data.propose),
        };
      }
    } catch {
      /* try the next candidate */
    }
  }

  const activity = text.match(/^\s*activity\s*:\s*([a-z0-9-]+)/im)?.[1];
  if (!activity) return null;
  const expertise = text.match(/^\s*expertise\s*:\s*(.+)$/im)?.[1] || '';
  const propose = text.match(/^\s*propose\s*:\s*(.+)$/im)?.[1] || '';
  return { activity: activity.toLowerCase(), expertise: asList(expertise), propose: asList(propose) };
}

const SKILL_FILE = /([a-z0-9][a-z0-9-]*)\/SKILL\.md\b/gi;

// Skills the session actually loaded: a call to the client's skill tool, or a
// read of a <skill>/SKILL.md file.
// OpenCode's skill tool takes `id` in the 2.4 binary; `name` and `skill` are
// accepted for other versions. Claude Code calls are normalized to the same
// shape by providers/transcript.mjs.
const READ_COMMAND = /^\s*(?:cat|head|tail|less|more|bat|sed)\b/;

// The shell tool: `bash` on Claude Code (and older OpenCode), `shell` on OpenCode.
export const isShell = (call) => ['bash', 'shell'].includes(call?.tool);

export function loadedSkills(toolCalls = []) {
  const loaded = new Set();
  for (const call of toolCalls) {
    const input = call?.input || {};
    if (call?.tool === 'skill') {
      // Claude Code namespaces a plugin skill (`sdlc:design`); the id is the last part.
      const id = input.id || input.name || input.skill;
      // A `client:` id is the client's own skill of that name, not a plugin skill.
      if (id && !String(id).startsWith('client:')) loaded.add(String(id).trim().replace(/^\//, '').split(':').pop().toLowerCase());
    }
    // Reading a SKILL.md counts as a load: the read tool, or a shell command that
    // prints the file (cat, head, tail, less, more, bat, sed). Listing, searching or
    // globbing for the path does not.
    if (call?.tool === 'read') {
      const file = input.filePath || input.file_path || input.path;
      if (typeof file === 'string') {
        for (const match of file.matchAll(SKILL_FILE)) loaded.add(match[1].toLowerCase());
      }
    } else if (isShell(call) && typeof input.command === 'string') {
      for (const part of input.command.split(/&&|\|\||;|\|/)) {
        if (!READ_COMMAND.test(part)) continue;
        for (const match of part.matchAll(SKILL_FILE)) loaded.add(match[1].toLowerCase());
      }
    }
  }
  return loaded;
}

export default function trigger(output, context) {
  const expectedActivity = String(context?.vars?.expectActivity || '').trim().toLowerCase();
  const expectedExpertise = asList(context?.vars?.expectExpertise);
  const expectedPropose = asList(context?.vars?.expectPropose);
  const anti = asList(context?.vars?.anti);
  const meta = context?.providerResponse?.metadata || {};
  // `loads` (default) scores the skills the session loaded and keeps the
  // self-reported route advisory. `report` scores the self-report instead, for
  // a client whose skill loads the trace cannot show.
  const mode = (process.env.EVAL_TRIGGER_SCORE || 'loads').toLowerCase() === 'report' ? 'report' : 'loads';
  const checks = [];
  const check = (name, pass, detail = '', advisory = false) => checks.push({ name, pass, detail, advisory });

  check('exit code', meta.exitCode === 0, `expected 0, got ${meta.exitCode}`);

  const used = (meta.toolCalls || []).map((call) => call.tool);
  for (const tool of ['write', 'edit']) {
    check(`tool ${tool} not used`, !used.includes(tool), `used: ${used.join(', ') || 'none'}`);
  }
  const changed = meta.changedFiles || [];
  check('no workspace changes', changed.length === 0, changed.join(', ') || 'none');

  const report = parseReport(output);
  check('routing report parses', report !== null, 'expected a JSON object or activity/expertise lines');

  const loaded = loadedSkills(meta.toolCalls || []);
  const loadedText = [...loaded].sort().join(', ') || 'none';
  const proposed = new Set(report?.propose || []);

  if (mode === 'loads') {
    check(`loaded ${expectedActivity}`, loaded.has(expectedActivity), `loaded: ${loadedText}`);
    for (const name of expectedExpertise) check(`loaded ${name}`, loaded.has(name), `loaded: ${loadedText}`);
    for (const name of anti) check(`did not load ${name}`, !loaded.has(name), `loaded: ${loadedText}`);
    for (const name of expectedPropose) check(`did not load proposed ${name}`, !loaded.has(name), `loaded: ${loadedText}`);
  }

  if (report) {
    const advisory = mode === 'loads';
    check(
      `reports activity ${expectedActivity}`,
      report.activity === expectedActivity,
      `got ${JSON.stringify(report.activity)}`,
      advisory,
    );
    const selectedExpertise = new Set(report.expertise);
    for (const name of expectedExpertise) {
      check(`reports expertise ${name}`, selectedExpertise.has(name), '', advisory);
    }
    const selected = new Set([report.activity, ...report.expertise]);
    for (const name of anti) {
      check(`does not report ${name}`, !selected.has(name), '', advisory);
    }
    // Surfacing an explicit-only proposal is visible output, so it is scored in
    // both modes.
    for (const name of expectedPropose) {
      check(`proposes ${name}`, proposed.has(name));
    }
    for (const name of proposed) {
      check(`does not also select proposed ${name}`, !selected.has(name), '', advisory);
    }
  }

  const scored = checks.filter((item) => !item.advisory);
  const failures = scored.filter((item) => !item.pass);
  const notes = checks.filter((item) => item.advisory && !item.pass);
  const label = (item) => `${item.name}${item.detail ? ` (${item.detail})` : ''}`;
  const advisoryText = notes.length ? `; advisory: ${notes.map(label).join('; ')}` : '';
  return {
    pass: failures.length === 0,
    score: failures.length === 0 ? 1 : 0,
    reason:
      (failures.length === 0
        ? `${scored.length} routing checks passed (${mode}; loaded: ${loadedText})`
        : failures.map(label).join('; ')) + advisoryText,
    // Advisory items are reported but never fail the case.
    componentResults: checks.map((item) => ({
      pass: item.advisory ? true : item.pass,
      score: item.pass ? 1 : 0,
      reason: `${item.advisory ? 'advisory: ' : ''}${item.name}${item.detail ? `: ${item.detail}` : ''}${item.advisory && !item.pass ? ' (mismatch)' : ''}`,
    })),
  };
}
