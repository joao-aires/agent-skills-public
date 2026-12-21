/* Both client transcripts reduce to one shape: canonical tool calls, the skills
 * the session loaded, tokens, cost and usage per model. */
import test from 'node:test';
import assert from 'node:assert/strict';
import { parseClaudeCode, parseOpenCode, subagentCalls } from '../providers/transcript.mjs';
import { claudeArgs } from '../providers/claude-code.mjs';
import { loadedSkills } from '../assertions/trigger.mjs';

const lines = (...events) => events.map((event) => JSON.stringify(event)).join('\n');

const claudeStream = lines(
  {
    type: 'system',
    subtype: 'init',
    session_id: 's-1',
    model: 'claude-sonnet-4-6',
    tools: ['Skill', 'Read', 'Bash', 'Agent'],
    skills: ['sdlc:design', 'sdlc:plan', 'design'],
    plugins: [{ name: 'sdlc', path: '/b/sdlc' }],
  },
  {
    type: 'assistant',
    parent_tool_use_id: null,
    message: { content: [{ type: 'text', text: 'Loading design.' }, { type: 'tool_use', id: 't1', name: 'Skill', input: { skill: 'sdlc:design' } }] },
  },
  { type: 'user', message: { content: [{ type: 'tool_result', tool_use_id: 't1', content: 'ok' }] } },
  {
    type: 'assistant',
    parent_tool_use_id: null,
    message: {
      content: [
        { type: 'tool_use', id: 't2', name: 'Read', input: { file_path: '/b/sdlc/skills/artifacts/SKILL.md' } },
        { type: 'tool_use', id: 't3', name: 'Bash', input: { command: 'cat /b/backend-development/skills/rest-api-design/SKILL.md | head' } },
        { type: 'tool_use', id: 't4', name: 'Bash', input: { command: 'ls /b/sdlc/skills/test/SKILL.md' } },
        { type: 'tool_use', id: 't7', name: 'Skill', input: { skill: 'design' } },
        { type: 'tool_use', id: 't8', name: 'Skill', input: { skill: 'plan' } },
        { type: 'tool_use', id: 't5', name: 'Agent', input: { description: 'T10 roster', prompt: 'Implement T10', subagent_type: 'general-purpose' } },
      ],
    },
  },
  {
    type: 'assistant',
    parent_tool_use_id: 't5',
    message: { content: [{ type: 'tool_use', id: 't6', name: 'Skill', input: { skill: 'sdlc:implement' } }, { type: 'text', text: 'sub text' }] },
  },
  {
    type: 'result',
    subtype: 'success',
    is_error: false,
    session_id: 's-1',
    result: 'Here is the design. Which option do you prefer?',
    total_cost_usd: 0.42,
    usage: { input_tokens: 10, cache_read_input_tokens: 100, cache_creation_input_tokens: 5, output_tokens: 50 },
    modelUsage: {
      'claude-sonnet-4-6': { inputTokens: 10, outputTokens: 50, cacheReadInputTokens: 100, cacheCreationInputTokens: 5, costUSD: 0.4 },
      'claude-haiku-4-5': { inputTokens: 20, outputTokens: 4, cacheReadInputTokens: 0, cacheCreationInputTokens: 0, costUSD: 0.02 },
    },
  },
);

test('a Claude Code stream reduces to canonical tool calls, loads, usage per model and inventory', () => {
  const parsed = parseClaudeCode(claudeStream);
  assert.equal(parsed.text, 'Here is the design. Which option do you prefer?');
  assert.equal(parsed.sessionId, 's-1');
  assert.equal(parsed.cost, 0.42);
  assert.deepEqual(
    parsed.toolCalls.map((call) => call.tool),
    ['skill', 'read', 'bash', 'bash', 'skill', 'skill', 'task', 'skill'],
  );
  assert.equal(parsed.toolCalls[0].input.id, 'design');
  assert.equal(parsed.toolCalls[0].input.plugin, 'sdlc');
  assert.equal(parsed.toolCalls[7].agent, 't5');
  // The client's own `design` skill is not the plugin's; a bare `plan` resolves to the plugin.
  assert.equal(parsed.toolCalls[4].input.id, 'client:design');
  assert.equal(parsed.toolCalls[5].input.id, 'plan');
  // Skill tool calls, SKILL.md reads and printing a SKILL.md count; listing one does not.
  assert.deepEqual([...loadedSkills(parsed.toolCalls)].sort(), ['artifacts', 'design', 'implement', 'plan', 'rest-api-design']);
  assert.deepEqual(Object.keys(parsed.usageByModel).sort(), ['claude-haiku-4-5', 'claude-sonnet-4-6']);
  assert.equal(parsed.usageByModel['claude-haiku-4-5'].cost_usd, 0.02);
  assert.equal(parsed.tokens.input, 135);
  assert.equal(parsed.tokens.output, 54);
  assert.deepEqual(parsed.inventory.skills, ['sdlc:design', 'sdlc:plan', 'design']);
  assert.deepEqual(parsed.inventory.plugins, ['sdlc']);
  assert.deepEqual(subagentCalls(parsed.toolCalls), [{ description: 'T10 roster', prompt: 'Implement T10', type: 'general-purpose' }]);
});

test('a Claude Code stream without a result event falls back to the main thread text', () => {
  const parsed = parseClaudeCode(lines({ type: 'assistant', message: { content: [{ type: 'text', text: 'partial' }] } }));
  assert.equal(parsed.text, 'partial');
  assert.equal(parsed.cost, 0);
  assert.deepEqual(parsed.usageByModel, {});
});

test('an OpenCode stream reduces to the same shape, with the configured model as fallback', () => {
  const stream = lines(
    { type: 'text', sessionID: 'ses_1', part: { text: 'Plan ready. ' } },
    { type: 'tool_use', part: { tool: 'skill', state: { status: 'completed', input: { id: 'plan' } } } },
    { type: 'tool_use', part: { tool: 'read', state: { status: 'completed', input: { filePath: '/b/sdlc/skills/system/SKILL.md' } } } },
    { type: 'tool_use', part: { tool: 'task', state: { status: 'completed', input: { description: 'T11', prompt: 'build T11' } } } },
    { type: 'step_finish', part: { cost: 0.01, tokens: { input: 100, output: 20, reasoning: 5, cache: { read: 7, write: 0 } } } },
    { type: 'step_finish', part: { cost: 0.02, modelID: 'other', tokens: { input: 50, output: 10 } } },
    { type: 'text', part: { text: 'Is this the right way?' } },
  );
  const parsed = parseOpenCode(stream, { model: 'opencode-go/deepseek-v4.1-flash' });
  assert.equal(parsed.text, 'Plan ready. Is this the right way?');
  assert.equal(parsed.sessionId, 'ses_1');
  assert.ok(Math.abs(parsed.cost - 0.03) < 1e-9);
  assert.deepEqual(parsed.tokens, { input: 150, output: 30, reasoning: 5 });
  assert.deepEqual([...loadedSkills(parsed.toolCalls)].sort(), ['plan', 'system']);
  assert.equal(parsed.usageByModel['opencode-go/deepseek-v4.1-flash'].output, 25);
  assert.equal(parsed.usageByModel['opencode-go/deepseek-v4.1-flash'].cache_read, 7);
  assert.equal(parsed.usageByModel.other.cost_usd, 0.02);
  assert.equal(subagentCalls(parsed.toolCalls).length, 1);
});

test('the Claude Code command isolates settings and MCP, passes each bundle and resumes later turns', () => {
  const first = claudeArgs({ model: 'sonnet', sources: ['/b/sdlc', '/b/backend-development'], sessionId: 'u-1', resume: false });
  assert.deepEqual(first.slice(0, 4), ['-p', '--output-format', 'stream-json', '--verbose']);
  assert.ok(first.join(' ').includes('--setting-sources project,local'));
  assert.ok(first.includes('--strict-mcp-config'));
  assert.equal(first.filter((arg) => arg === '--plugin-dir').length, 2);
  assert.ok(first.join(' ').includes('--session-id u-1'));
  const later = claudeArgs({ model: 'sonnet', sources: [], sessionId: 'u-1', resume: true, budget: 2 });
  assert.ok(later.join(' ').includes('--resume u-1'));
  assert.ok(later.join(' ').includes('--max-budget-usd 2'));
  assert.ok(!later.includes('--plugin-dir'));
});
