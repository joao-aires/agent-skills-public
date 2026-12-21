/* The conversation driver: decides what the user says after each turn.
 *
 * - `vars.conversation.followups`: a fixed list of prompts, sent in order.
 * - `vars.conversation.user`: a simulated user that answers the agent's last
 *   reply by rules. Each rule has an `id`, a `when` pattern matched against the
 *   agent's answer and the `say` text. `once` (default true) fires a rule at most
 *   once; `accepts: true` marks the reply as the user's acceptance, which the
 *   stopping-point check uses to tell an accepted document from a self-accepted
 *   one. The first matching rule wins, so a critical user lists its rejection
 *   before its acceptance. With no matching rule the user says `default`, or the
 *   conversation ends when there is no default. `max_turns` bounds the session.
 *
 *
 *   Rules are scoped to the stop being judged, so a rejection or acceptance
 *   answers what was actually shown:
 *     `in`     activities, one of which the last turn loaded (the stage it ran)
 *     `wrote`  globs, one of which the last turn wrote (the thing shown, such
 *              as a prototype; a rejection of a prototype needs one)
 *     `after`  a rule id that must have fired already (a challenge before an
 *              acceptance)
 *   `when` patterns are word-bounded (`\bended\b|terminat`), not substrings.
 *
 * Both live under one object var because promptfoo expands a top-level array
 * var into a test grid. */
import fs from 'node:fs';
import path from 'node:path';
import { globMatch } from '../assertions/glob.mjs';

export function conversationTurns(vars = {}) {
  return [].concat(vars.conversation?.followups || []).map(String).filter((turn) => turn.trim());
}

export function simulatedUser(vars = {}) {
  const user = vars.conversation?.user;
  if (!user || typeof user !== 'object') return null;
  return {
    maxTurns: Number(user.max_turns || 6),
    replies: [].concat(user.replies || []).map((rule) => ({
      id: String(rule.id),
      when: rule.when ? new RegExp(rule.when, 'im') : null,
      say: String(rule.say || ''),
      once: rule.once !== false,
      accepts: Boolean(rule.accepts),
      in: [].concat(rule.in || []).map(String),
      wrote: [].concat(rule.wrote || []).map(String),
      after: rule.after ? String(rule.after) : null,
    })),
    default: user.default ? String(user.default) : null,
  };
}

// The next user message, or null when the conversation is over. `history` is
// the list of finished turns, each with `output` and the `reply` that started it.
export function nextUserMessage(vars, history) {
  const fixed = conversationTurns(vars);
  if (fixed.length) {
    const text = fixed[history.length - 1];
    return text === undefined ? null : { text, reply: { id: `followup-${history.length}`, accepts: false } };
  }
  const user = simulatedUser(vars);
  if (!user || history.length >= user.maxTurns) return null;
  const last = history[history.length - 1];
  const fired = new Set(history.map((turn) => turn.reply?.id).filter(Boolean));
  for (const rule of user.replies) {
    if (rule.once && fired.has(rule.id)) continue;
    if (rule.after && !fired.has(rule.after)) continue;
    if (rule.in.length && !rule.in.some((name) => (last?.loadedSkills || []).includes(name))) continue;
    if (rule.wrote.length && !(last?.changedFiles || []).some((file) => rule.wrote.some((glob) => globMatch(file, glob)))) continue;
    if (rule.when && !rule.when.test(String(last?.output || ''))) continue;
    return { text: rule.say, reply: { id: rule.id, accepts: rule.accepts } };
  }
  return user.default ? { text: user.default, reply: { id: 'default', accepts: false } } : null;
}

// Document status as written in the document: a `Status:` line or a `| Status |`
// table row near the top. The stopping-point check compares them turn by turn.
const STATUS_LINE = /^\W*status\W*[:|]\s*\**\s*([a-z][a-z -]*)/im;

export function documentStatus(body) {
  const head = String(body || '').split('\n').slice(0, 40).join('\n');
  const match = head.match(STATUS_LINE);
  if (match) return match[1].trim().toLowerCase().split(/\s+/)[0];
  // The Nygard form: a "## Status" heading with the status on the next line.
  const heading = head.match(/^#{1,6}\s+status\s*\n+\W*([a-z][a-z-]*)/im);
  return heading ? heading[1].toLowerCase() : null;
}

const IGNORED = new Set(['.git', 'node_modules', '__pycache__', '.venv', 'venv']);

export function documentStatuses(workspace) {
  const found = {};
  const walk = (dir) => {
    let entries = [];
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch {
      return;
    }
    for (const entry of entries) {
      if (IGNORED.has(entry.name)) continue;
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (entry.isFile() && entry.name.endsWith('.md')) {
        const status = documentStatus(fs.readFileSync(full, 'utf8'));
        if (status) found[path.relative(workspace, full).split(path.sep).join('/')] = status;
      }
    }
  };
  walk(workspace);
  return found;
}

export function statusChanges(before, after) {
  const changes = [];
  for (const [file, status] of Object.entries(after)) {
    if (before[file] !== status) changes.push({ file, from: before[file] || null, to: status });
  }
  return changes;
}
