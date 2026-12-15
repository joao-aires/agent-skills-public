/* Transcript parsing for the two clients the suite drives. Both parsers return
 * the same shape, so the assertions never need to know which client ran:
 *
 *   { text, toolCalls: [{ tool, name, status, input, agent }], cost, tokens,
 *     usageByModel: { <model>: { input, output, cache_read, cache_write, cost_usd } },
 *     sessionId, inventory }
 *
 * `tool` is a lower-case canonical name (skill, read, bash, write, edit, task,
 * glob, grep, webfetch, websearch); `name` keeps the client's own tool name.
 * A change to either event stream fails loudly in the provider tests. */

function jsonLines(stdout) {
  const events = [];
  for (const line of String(stdout || '').split('\n')) {
    if (!line.trim().startsWith('{')) continue;
    try {
      events.push(JSON.parse(line));
    } catch {
      /* non-event line: ignore */
    }
  }
  return events;
}

function addUsage(usage, model, part) {
  const row = usage[model] || { input: 0, output: 0, cache_read: 0, cache_write: 0, cost_usd: 0 };
  row.input += part.input || 0;
  row.output += part.output || 0;
  row.cache_read += part.cache_read || 0;
  row.cache_write += part.cache_write || 0;
  row.cost_usd += part.cost_usd || 0;
  usage[model] = row;
}

// OpenCode `run --format json`: `text`, `tool_use` and `step_finish` events.
// A step does not always name its model; the configured model is the fallback.
export function parseOpenCode(stdout, { model = 'unknown' } = {}) {
  const events = jsonLines(stdout);
  const text = events
    .filter((event) => event.type === 'text')
    .map((event) => event.part?.text || '')
    .join('');
  const toolCalls = events
    .filter((event) => event.type === 'tool_use')
    .map((event) => ({
      tool: String(event.part?.tool || '').toLowerCase(),
      name: event.part?.tool,
      status: event.part?.state?.status,
      input: event.part?.state?.input,
      agent: null,
    }));
  const tokens = { input: 0, output: 0, reasoning: 0 };
  const usageByModel = {};
  let cost = 0;
  for (const event of events) {
    if (event.type !== 'step_finish') continue;
    const usage = event.part?.tokens || {};
    tokens.input += usage.input || 0;
    tokens.output += usage.output || 0;
    tokens.reasoning += usage.reasoning || 0;
    cost += event.part?.cost || 0;
    const stepModel = event.part?.modelID || event.part?.model || event.modelID || model;
    addUsage(usageByModel, stepModel, {
      input: usage.input,
      output: (usage.output || 0) + (usage.reasoning || 0),
      cache_read: usage.cache?.read,
      cache_write: usage.cache?.write,
      cost_usd: event.part?.cost,
    });
  }
  const sessionId = events.find((event) => event.sessionID)?.sessionID || null;
  return { text, toolCalls, cost, tokens, usageByModel, sessionId, inventory: null };
}

// Claude Code tool names mapped to the canonical names the assertions use.
const CLAUDE_TOOLS = {
  Skill: 'skill',
  Read: 'read',
  Bash: 'bash',
  Write: 'write',
  Edit: 'edit',
  MultiEdit: 'edit',
  NotebookEdit: 'edit',
  Agent: 'task',
  Task: 'task',
  Glob: 'glob',
  Grep: 'grep',
  WebFetch: 'webfetch',
  WebSearch: 'websearch',
  TodoWrite: 'todowrite',
};

function claudeInput(tool, input = {}, unnamespaced = new Set()) {
  // The Skill tool takes `skill`, namespaced by plugin (`sdlc:design`). The
  // canonical input keeps `id` without the namespace, like OpenCode's tool. A
  // bare name that is also a client or personal skill (Claude Code ships its own
  // `design`) resolves to that skill, so it keeps a `client:` prefix and never
  // counts as the plugin skill of the same name.
  if (tool === 'skill') {
    const raw = String(input.skill || input.name || input.command || '').replace(/^\//, '');
    if (!raw.includes(':') && unnamespaced.has(raw)) return { ...input, id: `client:${raw}`, plugin: null };
    return { ...input, id: raw.split(':').pop(), plugin: raw.includes(':') ? raw.split(':')[0] : null };
  }
  if (tool === 'read') return { ...input, filePath: input.file_path || input.path };
  return input;
}

// Claude Code `-p --output-format stream-json --verbose`: a `system/init` event,
// `assistant` and `user` message events, and one `result` event with the cost
// and `modelUsage` per model. Subagent messages carry `parent_tool_use_id`.
export function parseClaudeCode(stdout) {
  const events = jsonLines(stdout);
  const init = events.find((event) => event.type === 'system' && event.subtype === 'init') || null;
  const result = [...events].reverse().find((event) => event.type === 'result') || null;
  const skillNames = [].concat(init?.skills || []).map((item) => (typeof item === 'string' ? item : item?.name)).filter(Boolean);
  const unnamespaced = new Set(skillNames.filter((name) => !name.includes(':')));
  const toolCalls = [];
  const texts = [];
  for (const event of events) {
    if (event.type !== 'assistant') continue;
    for (const block of [].concat(event.message?.content || [])) {
      if (block?.type === 'tool_use') {
        const tool = CLAUDE_TOOLS[block.name] || String(block.name || '').toLowerCase();
        toolCalls.push({
          tool,
          name: block.name,
          status: 'called',
          input: claudeInput(tool, block.input || {}, unnamespaced),
          agent: event.parent_tool_use_id || null,
        });
      } else if (block?.type === 'text' && !event.parent_tool_use_id) {
        texts.push(block.text || '');
      }
    }
  }
  const usageByModel = {};
  for (const [model, usage] of Object.entries(result?.modelUsage || {})) {
    addUsage(usageByModel, model, {
      input: usage.inputTokens,
      output: usage.outputTokens,
      cache_read: usage.cacheReadInputTokens,
      cache_write: usage.cacheCreationInputTokens,
      cost_usd: usage.costUSD,
    });
  }
  // modelUsage covers subagents and side calls on other models; `usage` covers
  // the main loop only, so it is the fallback.
  const usage = result?.usage || {};
  const rows = Object.values(usageByModel);
  const tokens = rows.length
    ? {
        input: rows.reduce((sum, row) => sum + row.input + row.cache_read + row.cache_write, 0),
        output: rows.reduce((sum, row) => sum + row.output, 0),
        reasoning: 0,
      }
    : {
        input: (usage.input_tokens || 0) + (usage.cache_read_input_tokens || 0) + (usage.cache_creation_input_tokens || 0),
        output: usage.output_tokens || 0,
        reasoning: 0,
      };
  // The result event carries the final answer; fall back to the main thread's text.
  const text = typeof result?.result === 'string' && result.result.trim() ? result.result : texts.join('\n');
  return {
    text,
    toolCalls,
    cost: Number(result?.total_cost_usd || 0),
    tokens,
    usageByModel,
    sessionId: result?.session_id || init?.session_id || null,
    isError: Boolean(result?.is_error),
    inventory: init
      ? {
          model: init.model || null,
          skills: skillNames,
          plugins: [].concat(init.plugins || []).map((item) => (typeof item === 'string' ? item : item?.name)).filter(Boolean),
          tools: [].concat(init.tools || []),
        }
      : null,
  };
}

// Subagent launches: Claude Code's Agent/Task tool, OpenCode's task tool. The
// prompt and description show which ticket a context was started for.
export function subagentCalls(toolCalls = []) {
  return toolCalls
    .filter((call) => call?.tool === 'task')
    .map((call) => ({
      description: String(call.input?.description || ''),
      prompt: String(call.input?.prompt || ''),
      type: call.input?.subagent_type || call.input?.subagentType || null,
    }));
}
