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

const text = () => {
  if (cached === undefined) {
    try { cached = fs.readFileSync(TEXT_PATH, 'utf8').trim(); } catch { cached = null; }
  }
  return cached;
};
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
    if (!first || !first.parts?.length || hasMarker(first.parts)) return;
    if (client && await isChild((id) => client.session.get({ path: { id } }), first.info.sessionID)) return;
    first.parts.unshift({ ...first.parts[0], type: 'text', text: body });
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
      if (first && hasMarker(first.content)) return;
      if (await isChild(ctx.session.get ? (id) => ctx.session.get({ sessionID: id }) : null, event.sessionID)) return;
      if (first && Array.isArray(first.content)) first.content.unshift({ type: 'text', text: body });
      else event.messages.push({ role: 'user', content: [{ type: 'text', text: body }] });
    } catch (err) {
      console.error('[conditor] session bootstrap failed:', err);
    }
  };
  for (const name of ['context', 'compaction', 'generate']) {
    try { await ctx.session.hook(name, inject); } catch (err) { console.error(`[conditor] hook ${name}:`, err); }
  }
}

export default { id: 'conditor-sdlc', server: ConditorPlugin, setup };
