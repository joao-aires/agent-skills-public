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

export default function trigger(output, context) {
  const expectedActivity = String(context?.vars?.expectActivity || '').trim().toLowerCase();
  const expectedExpertise = asList(context?.vars?.expectExpertise);
  const expectedPropose = asList(context?.vars?.expectPropose);
  const anti = asList(context?.vars?.anti);
  const meta = context?.providerResponse?.metadata || {};
  const checks = [];
  const check = (name, pass, detail = '') => checks.push({ name, pass, detail });

  check('exit code', meta.exitCode === 0, `expected 0, got ${meta.exitCode}`);

  const used = (meta.toolCalls || []).map((call) => call.tool);
  for (const tool of ['write', 'edit']) {
    check(`tool ${tool} not used`, !used.includes(tool), `used: ${used.join(', ') || 'none'}`);
  }
  const changed = meta.changedFiles || [];
  check('no workspace changes', changed.length === 0, changed.join(', ') || 'none');

  const report = parseReport(output);
  check('routing report parses', report !== null, 'expected a JSON object or activity/expertise lines');

  if (report) {
    check(
      `activity is ${expectedActivity}`,
      report.activity === expectedActivity,
      `got ${JSON.stringify(report.activity)}`,
    );
    const selectedExpertise = new Set(report.expertise);
    for (const name of expectedExpertise) {
      check(`expertise includes ${name}`, selectedExpertise.has(name));
    }
    const selected = new Set([report.activity, ...report.expertise]);
    for (const name of anti) {
      check(`does not select ${name}`, !selected.has(name));
    }
    const proposed = new Set(report.propose);
    for (const name of expectedPropose) {
      check(`proposes ${name}`, proposed.has(name));
    }
    for (const name of proposed) {
      check(`does not also select proposed ${name}`, !selected.has(name));
    }
  }

  const failures = checks.filter((item) => !item.pass);
  return {
    pass: failures.length === 0,
    score: failures.length === 0 ? 1 : 0,
    reason:
      failures.length === 0
        ? `${checks.length} routing checks passed`
        : failures.map((item) => `${item.name}${item.detail ? ` (${item.detail})` : ''}`).join('; '),
    componentResults: checks.map((item) => ({
      pass: item.pass,
      score: item.pass ? 1 : 0,
      reason: `${item.name}${item.detail ? `: ${item.detail}` : ''}`,
    })),
  };
}
