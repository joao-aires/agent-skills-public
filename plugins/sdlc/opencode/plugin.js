// Session bootstrap for OpenCode: puts a block of hooks/session-bootstrap.md at the
// start of the first user message: <conditor-session> when the nearest .conditor.md
// above the project folder switches the process on, otherwise <conditor-dormant>.
// It is checked on each request, so /letsgo takes effect on the next message. Delegate
// (child) sessions are skipped: they follow their brief. CONDITOR_BOOTSTRAP=off sends
// nothing; CONDITOR_BOOTSTRAP=on acts as switched on. Works with the V1 (named export)
// and V2 ({ id, setup }) plugin hosts.
// The injection shape follows obra/superpowers' OpenCode plugin (MIT).
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const TEXT_PATH = path.resolve(here, '../hooks/session-bootstrap.md');
const SESSION = 'conditor-session';
const DORMANT = 'conditor-dormant';
const TURN = 'conditor-turn';
let cached;

const block = (all, tag) => {
  const start = all.indexOf(`<${tag}>`);
  const end = all.indexOf(`</${tag}>`);
  return start < 0 || end < 0 ? null : all.slice(start, end + tag.length + 3);
};
const read = () => {
  if (cached === undefined) {
    // The text names the skill search script by a placeholder; give it this install's path.
    try { cached = fs.readFileSync(TEXT_PATH, 'utf8').split('{{SKILL_SEARCH}}').join(path.resolve(here, '../skills/system/scripts/search-skills.sh')); } catch { cached = null; }
  }
  return cached;
};
const text = (tag) => (read() ? block(read(), tag) : null);
const disabled = () => process.env.CONDITOR_BOOTSTRAP === 'off';
// On when the nearest .conditor.md, from the folder up, does not say "process: off".
const switchedOn = (dir) => {
  if (process.env.CONDITOR_BOOTSTRAP === 'on') return true;
  let d = path.resolve(dir || process.cwd());
  for (;;) {
    const file = path.join(d, '.conditor.md');
    try {
      if (fs.statSync(file).isFile()) return !/^[ \t]*process:[ \t]*off[ \t]*\r?$/im.test(fs.readFileSync(file, 'utf8'));
    } catch { /* no marker here */ }
    const up = path.dirname(d);
    if (up === d) return false;
    d = up;
  }
};
const isBlock = (tag) => (p) => p && p.type === 'text' && typeof p.text === 'string' && p.text.startsWith(`<${tag}>`);
// A V1 text part of our own: a copy of `ref` would reuse its id and any file fields.
const part = (ref, tag, body) => ({
  id: `${ref.id || 'prt'}_${tag}`, sessionID: ref.sessionID, messageID: ref.messageID, type: 'text', text: body,
});
// A V2 message may carry its text as a plain string; make it a list so a block can be added.
const listed = (message) => {
  if (message && typeof message.content === 'string') message.content = [{ type: 'text', text: message.content }];
  return message;
};
const has = (parts, tag) => (parts || []).some(isBlock(tag));
// The session or dormant block goes once at the start; the short turn reminder goes on
// the latest user message of each request, which the host does not store.
const plan = (dir) => {
  const on = switchedOn(dir);
  return { on, tag: on ? SESSION : DORMANT, body: text(on ? SESSION : DORMANT), turn: on ? text(TURN) : null };
};

const children = new Map();
const isChild = async (lookup, sessionID) => {
  if (!sessionID || typeof lookup !== 'function') return false;
  if (children.has(sessionID)) return children.get(sessionID);
  let child = false;
  try {
    const result = await lookup(sessionID);
    const session = result && typeof result === 'object' && 'data' in result ? result.data : result;
    child = Boolean(session && typeof session.parentID === 'string' && session.parentID.length);
  } catch { return false; }
  children.set(sessionID, child);
  return child;
};

// V1 host (OpenCode 1.x)
export const ConditorPlugin = async ({ client, directory } = {}) => ({
  'experimental.chat.messages.transform': async (_input, output) => {
    const { on, tag, body, turn } = plan(directory);
    if (disabled() || !body || !output.messages?.length) return;
    const first = output.messages.find((m) => m.info?.role === 'user');
    if (!first || !first.parts?.length) return;
    if (client && await isChild((id) => client.session.get({ path: { id } }), first.info.sessionID)) return;
    if (on) first.parts = first.parts.filter((p) => !isBlock(DORMANT)(p));
    if (!has(first.parts, tag)) first.parts.unshift(part(first.parts[0], tag, body));
    const users = output.messages.filter((m) => m.info?.role === 'user');
    const last = users[users.length - 1];
    if (turn && last && last !== first && last.parts?.length && !has(last.parts, TURN)) {
      last.parts.push(part(last.parts[last.parts.length - 1], TURN, turn));
    }
  },
});

// V2 host (OpenCode 2.x)
async function setup(ctx) {
  if (!ctx?.session || typeof ctx.session.hook !== 'function') return;
  const inject = async (event) => {
    try {
      const { on, tag, body, turn } = plan(ctx.directory);
      if (disabled() || !body || !event.messages?.length) return;
      const first = listed(event.messages.find((m) => m.role === 'user'));
      if (await isChild(ctx.session.get ? (id) => ctx.session.get({ sessionID: id }) : null, event.sessionID)) return;
      if (on && first && Array.isArray(first.content)) first.content = first.content.filter((p) => !isBlock(DORMANT)(p));
      if (first && has(first.content, tag)) { /* already carries the block */ }
      else if (first && Array.isArray(first.content)) first.content.unshift({ type: 'text', text: body });
      else event.messages.push({ role: 'user', content: [{ type: 'text', text: body }] });
      const users = event.messages.filter((m) => m.role === 'user');
      const last = listed(users[users.length - 1]);
      if (turn && last && last !== first && Array.isArray(last.content) && !has(last.content, TURN)) {
        last.content.push({ type: 'text', text: turn });
      }
    } catch (err) {
      console.error('[conditor] session bootstrap failed:', err);
    }
  };
  for (const name of ['context', 'compaction', 'generate']) {
    try { await ctx.session.hook(name, inject); } catch (err) { console.error(`[conditor] hook ${name}:`, err); }
  }
}

export default { id: 'conditor-sdlc', server: ConditorPlugin, setup };
