// Session bootstrap for OpenCode: puts the text in
// skills/system/references/session-bootstrap.md at the start of the first user message,
// so the agent starts software work with the Conditor activities. Delegate (child)
// sessions are skipped: they follow their brief. Set CONDITOR_BOOTSTRAP=off to drive
// activities by hand. Works with the V1 (named export) and V2 ({ id, setup }) plugin hosts.
// The injection shape follows obra/superpowers' OpenCode plugin (MIT).
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const TEXT_PATH = path.resolve(here, '../skills/system/references/session-bootstrap.md');
const MARKER = '<conditor-session>';
let cached;

const TURN = '<conditor-turn>';
const block = (all, tag) => {
  const start = all.indexOf(`<${tag}>`);
  const end = all.indexOf(`</${tag}>`);
  return start < 0 || end < 0 ? null : all.slice(start, end + tag.length + 3);
};
const read = () => {
  if (cached === undefined) {
    // The text names the skill search script by a placeholder; give it this install's path.
    try { cached = fs.readFileSync(TEXT_PATH, 'utf8').replaceAll('{{SKILL_SEARCH}}', path.resolve(here, '../skills/system/scripts/search-skills.sh')); } catch { cached = null; }
  }
  return cached;
};
// The session block goes once at the start; the short turn reminder goes on the latest
// user message of each request, which the host does not store.
const text = () => (read() ? block(read(), 'conditor-session') : null);
const turnText = () => (read() ? block(read(), 'conditor-turn') : null);
const hasTurn = (parts) => (parts || []).some((p) => p && p.type === 'text' && typeof p.text === 'string' && p.text.startsWith(TURN));
const disabled = () => process.env.CONDITOR_BOOTSTRAP === 'off';
const hasMarker = (parts) => (parts || []).some((p) => p && p.type === 'text' && typeof p.text === 'string' && p.text.startsWith(MARKER));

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
export const ConditorPlugin = async ({ client }) => ({
  'experimental.chat.messages.transform': async (_input, output) => {
    const body = text();
    if (disabled() || !body || !output.messages?.length) return;
    const first = output.messages.find((m) => m.info?.role === 'user');
    if (!first || !first.parts?.length) return;
    if (client && await isChild((id) => client.session.get({ path: { id } }), first.info.sessionID)) return;
    if (!hasMarker(first.parts)) first.parts.unshift({ ...first.parts[0], type: 'text', text: body });
    const users = output.messages.filter((m) => m.info?.role === 'user');
    const last = users[users.length - 1];
    const turn = turnText();
    if (turn && last && last !== first && last.parts?.length && !hasTurn(last.parts)) {
      last.parts.push({ ...last.parts[last.parts.length - 1], type: 'text', text: turn });
    }
  },
});

// V2 host (OpenCode 2.x)
async function setup(ctx) {
  if (!ctx?.session || typeof ctx.session.hook !== 'function') return;
  const inject = async (event) => {
    try {
      const body = text();
      if (disabled() || !body || !event.messages?.length) return;
      const first = event.messages.find((m) => m.role === 'user');
      if (await isChild(ctx.session.get ? (id) => ctx.session.get({ sessionID: id }) : null, event.sessionID)) return;
      if (first && hasMarker(first.content)) { /* already carries the session block */ }
      else if (first && Array.isArray(first.content)) first.content.unshift({ type: 'text', text: body });
      else event.messages.push({ role: 'user', content: [{ type: 'text', text: body }] });
      const users = event.messages.filter((m) => m.role === 'user');
      const last = users[users.length - 1];
      const turn = turnText();
      if (turn && last && last !== first && Array.isArray(last.content) && !hasTurn(last.content)) {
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
