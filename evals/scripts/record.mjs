/* Turn the raw promptfoo output of one run directory into record.json and
 * summary.md. Each case, variant and repeat is one entry; the field list is
 * described in records/README.md. */
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const SCHEMA = 4;

function git(args) {
  const out = spawnSync('git', args, { encoding: 'utf8' });
  return out.status === 0 ? out.stdout.trim() : '';
}

export function revisionInfo(env = process.env) {
  const head = git(['rev-parse', 'HEAD']);
  return {
    revision: env.EVAL_BUILD || head || 'unknown',
    dirty: env.EVAL_BUILD ? false : git(['status', '--porcelain']) !== '',
  };
}

// raw/<variant>-r<repeat>.json; provider metadata wins when present.
function labelFromName(name) {
  const match = String(name).match(/^(conditor|baseline)-r(\d+)\.json$/);
  return match ? { variant: match[1], repeat: Number(match[2]) } : { variant: 'conditor', repeat: 1 };
}

export function runEntries(raw, label) {
  return (raw.results?.results || []).map((result) => {
    const vars = result.testCase?.vars || {};
    const testMeta = result.testCase?.metadata || {};
    const meta = result.response?.metadata || {};
    const stage = testMeta.stage || vars.stage;
    const turnSpecs = [].concat(vars.expect?.turns || []);
    return {
      case: result.testCase?.description || vars.id,
      variant: meta.variant || label.variant,
      repeat: meta.repeat || label.repeat,
      gate: testMeta.gate || vars.gate,
      stage,
      kind: testMeta.kind || vars.kind,
      verdict: result.success ? 'pass' : result.error && !result.gradingResult ? 'error' : 'fail',
      score: result.score,
      reason: result.gradingResult?.reason || result.error || '',
      exit: meta.exitCode,
      duration_ms: result.latencyMs ?? meta.durationMs ?? 0,
      cost_usd: result.cost || 0,
      tokens: result.tokenUsage?.total || 0,
      model: meta.model,
      provider: meta.provider || 'opencode',
      provider_version: meta.version,
      // Tokens and cost per model, including subagents on other models.
      usage_by_model: meta.usageByModel || {},
      // Install-size grids run one case with several bundle sets.
      bundles: vars.bundles || 'sdlc',
      skills: meta.skills || [],
      tools: [...new Set((meta.toolCalls || []).map((call) => call.tool))],
      changed_files: meta.changedFiles || [],
      loaded_skills: meta.loadedSkills || [],
      // One entry per turn; a single-prompt case has one. A conversation case may
      // label each turn with the stage it moves into (expect.turns[].stage).
      turns: (meta.turns || []).map((turn, index) => ({
        turn: turn.turn ?? index + 1,
        stage: turnSpecs[index]?.stage || stage,
        exit: turn.exitCode,
        tokens: turn.tokens?.total || 0,
        cost_usd: turn.cost || 0,
        duration_ms: turn.durationMs || 0,
        loaded_skills: turn.loadedSkills || [],
        changed_files: turn.changedFiles || [],
        reply: turn.reply?.id || null,
        status_changes: turn.statusChanges || [],
        usage_by_model: turn.usageByModel || {},
      })),
      workspace: meta.workingDir,
      trace: meta.trace || null,
      output: String(result.response?.output || '').slice(0, 3000),
      // The advisory judge's inputs: rubric, decisions and screenshots.
      ...(vars.judge ? { judge: { status: 'not-run', ...vars.judge } } : {}),
    };
  });
}

// Sum usage_by_model across runs: one row per model.
export function modelUsage(entries) {
  const total = {};
  for (const entry of entries) {
    for (const [model, row] of Object.entries(entry.usage_by_model || {})) {
      const into = total[model] || { input: 0, output: 0, cache_read: 0, cache_write: 0, cost_usd: 0 };
      for (const key of Object.keys(into)) into[key] += row[key] || 0;
      total[model] = into;
    }
  }
  return total;
}

function tally(entries) {
  return {
    runs: entries.length,
    pass: entries.filter((item) => item.verdict === 'pass').length,
    fail: entries.filter((item) => item.verdict === 'fail').length,
    error: entries.filter((item) => item.verdict === 'error').length,
    cost_usd: entries.reduce((sum, item) => sum + item.cost_usd, 0),
    tokens: entries.reduce((sum, item) => sum + item.tokens, 0),
    duration_ms: entries.reduce((sum, item) => sum + (item.duration_ms || 0), 0),
  };
}

// Usage per stage and variant, from turns when the run recorded them.
export function stageUsage(runs) {
  const rows = new Map();
  for (const run of runs) {
    const parts = run.turns?.length
      ? run.turns
      : [{ stage: run.stage, tokens: run.tokens, cost_usd: run.cost_usd, duration_ms: run.duration_ms }];
    for (const part of parts) {
      const key = `${run.variant}\u0000${part.stage || 'unknown'}`;
      const row = rows.get(key) || { variant: run.variant, stage: part.stage || 'unknown', turns: 0, tokens: 0, cost_usd: 0, duration_ms: 0 };
      row.turns += 1;
      row.tokens += part.tokens || 0;
      row.cost_usd += part.cost_usd || 0;
      row.duration_ms += part.duration_ms || 0;
      rows.set(key, row);
    }
  }
  return [...rows.values()].sort((a, b) => a.variant.localeCompare(b.variant) || a.stage.localeCompare(b.stage));
}

export function buildRecord(raws, { env = process.env, revision = revisionInfo(env), runId } = {}) {
  const runs = raws.flatMap(({ raw, label }) => runEntries(raw, label));
  runs.sort((a, b) => a.case.localeCompare(b.case) || a.variant.localeCompare(b.variant) || a.repeat - b.repeat);
  const variants = [...new Set(runs.map((item) => item.variant))].sort();
  const cases = [];
  for (const id of [...new Set(runs.map((item) => item.case))]) {
    for (const variant of variants) {
      const subset = runs.filter((item) => item.case === id && item.variant === variant);
      if (subset.length) cases.push({ case: id, variant, ...tally(subset) });
    }
  }
  const first = raws[0]?.raw || {};
  const provider = runs[0]?.provider || env.EVAL_PROVIDER || 'opencode';
  return {
    schema: SCHEMA,
    run: {
      id: runId || first.evalId || `run-${Date.now()}`,
      timestamp: first.results?.timestamp || new Date().toISOString(),
      gate: env.EVAL_GATE || 'local',
      revision: revision.revision,
      dirty: revision.dirty,
      variants,
      repeats: Math.max(0, ...runs.map((item) => item.repeat)),
    },
    subject:
      provider === 'claude-code'
        ? {
            provider,
            provider_bin: env.CLAUDE_BIN || 'claude',
            provider_version: runs[0]?.provider_version || 'unknown',
            model: runs[0]?.model || env.CLAUDE_MODEL || 'sonnet',
            build: env.EVAL_BUILD || 'working-tree',
            data_home: 'signed-in user login; user settings not loaded',
            config: 'bundles as --plugin-dir; --setting-sources project,local; no MCP servers; web fetch and search disallowed',
          }
        : {
            provider,
            provider_bin: env.OPENCODE_BIN || 'opencode',
            provider_version: runs[0]?.provider_version || 'unknown',
            model: runs[0]?.model || env.OPENCODE_MODEL || 'opencode-go/deepseek-v4.1-flash',
            build: env.EVAL_BUILD || 'working-tree',
            data_home: env.OPENCODE_DATA_HOME ? 'seeded XDG_DATA_HOME' : 'inherited XDG_DATA_HOME',
            config: 'isolated XDG_CONFIG_HOME; only opencode/opencode.json; web and search denied',
          },
    totals: Object.fromEntries(variants.map((variant) => [variant, tally(runs.filter((item) => item.variant === variant))])),
    cases,
    stages: stageUsage(runs),
    models: Object.fromEntries(variants.map((variant) => [variant, modelUsage(runs.filter((item) => item.variant === variant))])),
    runs,
  };
}

function cell(value) {
  return String(value).replace(/\|/g, '\\|');
}

export function summaryMarkdown(record) {
  const totals = Object.entries(record.totals)
    .map(([variant, t]) => `- ${variant}: ${t.pass}/${t.runs} pass, ${t.fail} fail, ${t.error} error; ${t.tokens} tokens; $${t.cost_usd.toFixed(3)}`)
    .join('\n');
  const caseRows = record.cases
    .map((item) => `| ${item.case} | ${item.variant} | ${item.pass}/${item.runs} | ${item.fail} | ${item.error} | ${item.tokens} | ${Math.round(item.duration_ms / 100) / 10}s |`)
    .join('\n');
  const runRows = record.runs
    .map(
      (item) =>
        `| ${item.case} | ${item.variant} | ${item.repeat} | ${item.verdict} | ${item.tokens} | ${Math.round((item.duration_ms || 0) / 100) / 10}s | ${cell(item.reason).slice(0, 110)} |`,
    )
    .join('\n');
  const stageRows = (record.stages || [])
    .map((item) => `| ${item.stage} | ${item.variant} | ${item.turns} | ${item.tokens} | $${item.cost_usd.toFixed(3)} | ${Math.round(item.duration_ms / 100) / 10}s |`)
    .join('\n');
  const modelRows = Object.entries(record.models || {})
    .flatMap(([variant, models]) =>
      Object.entries(models).map(
        ([model, row]) => `| ${cell(model)} | ${variant} | ${row.input} | ${row.output} | ${row.cache_read} | ${row.cache_write} | $${row.cost_usd.toFixed(3)} |`,
      ),
    )
    .join('\n');
  return `# Eval run ${record.run.id}

- Started: ${record.run.timestamp}
- Gate: ${record.run.gate}
- Revision: \`${record.run.revision}\`${record.run.dirty ? ' (uncommitted changes)' : ''}
- Subject: \`${record.subject.model}\` through ${record.subject.provider} \`${record.subject.provider_version}\`
- Data home: ${record.subject.data_home}
- Variants: ${record.run.variants.join(', ')}; ${record.run.repeats} repeat(s)

${totals}

## Per case

| Case | Variant | Pass | Fail | Error | Tokens | Time |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
${caseRows}

## Per stage

| Stage | Variant | Turns | Tokens | Cost | Time |
| --- | --- | ---: | ---: | ---: | ---: |
${stageRows}

## Per model

| Model | Variant | Input | Output | Cache read | Cache write | Cost |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
${modelRows}

## Per run

| Case | Variant | Repeat | Verdict | Tokens | Time | Reason |
| --- | --- | ---: | --- | ---: | ---: | --- |
${runRows}

Deterministic assertions carry the verdict. The baseline variant runs without Conditor skills and does not gate. Judge output, when present, is advisory and does not change any result. Traces and changed-file excerpts are under \`traces/<variant>/r<repeat>/\`.
`;
}

const invoked = process.argv[1] ? path.resolve(process.argv[1]) : '';
if (invoked === fileURLToPath(import.meta.url)) {
  const [runDirArg] = process.argv.slice(2);
  if (!runDirArg) {
    console.error('usage: node scripts/record.mjs <run-dir>   (reads <run-dir>/raw/<variant>-r<repeat>.json)');
    process.exit(2);
  }
  const runDir = path.resolve(runDirArg);
  const rawDir = path.join(runDir, 'raw');
  const raws = fs
    .readdirSync(rawDir)
    .filter((name) => name.endsWith('.json'))
    .sort()
    .map((name) => ({ raw: JSON.parse(fs.readFileSync(path.join(rawDir, name), 'utf8')), label: labelFromName(name) }));
  const record = buildRecord(raws, { runId: path.basename(runDir) });
  fs.writeFileSync(path.join(runDir, 'record.json'), JSON.stringify(record, null, 2) + '\n');
  fs.writeFileSync(path.join(runDir, 'summary.md'), summaryMarkdown(record));
  console.log(runDir);
}
