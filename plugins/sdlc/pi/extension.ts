// Session bootstrap for Pi: adds the text in
// skills/system/references/session-bootstrap.md before the conversation on each request,
// so the agent starts software work with the Conditor activities, also after compaction,
// and the short turn reminder at the end of each later request.
// Set CONDITOR_BOOTSTRAP=off to drive activities by hand.
// The injection shape follows obra/superpowers' Pi extension (MIT).
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const TEXT_PATH = resolve(dirname(fileURLToPath(import.meta.url)), "../skills/system/references/session-bootstrap.md");
const MARKER = "<conditor-session>";
let cached: string | null | undefined;

function block(tag: string): string | null {
	if (cached === undefined) {
		// The text names the skill search script by a placeholder; give it this install's path.
		try { cached = readFileSync(TEXT_PATH, "utf8").split("{{SKILL_SEARCH}}").join(resolve(dirname(fileURLToPath(import.meta.url)), "../skills/system/scripts/search-skills.sh")); } catch { cached = null; }
	}
	if (!cached) return null;
	const start = cached.indexOf(`<${tag}>`);
	const end = cached.indexOf(`</${tag}>`);
	return start < 0 || end < 0 ? null : cached.slice(start, end + tag.length + 3);
}

function carries(message: unknown): boolean {
	const content = (message as { content?: unknown }).content;
	if (typeof content === "string") return content.includes(MARKER);
	return Array.isArray(content) && content.some((p) => typeof p?.text === "string" && p.text.includes(MARKER));
}

export default function conditorSession(pi: any) {
	pi.on("context", async (event: { messages: unknown[] }) => {
		const body = block("conditor-session");
		if (process.env.CONDITOR_BOOTSTRAP === "off" || !body) return;
		let messages = event.messages;
		if (!messages.some(carries)) {
			let at = 0;
			while ((messages[at] as { role?: string } | undefined)?.role === "compactionSummary") at += 1;
			const message = { role: "user", content: [{ type: "text", text: body }], timestamp: Date.now() };
			messages = [...messages.slice(0, at), message, ...messages.slice(at)];
		}
		// The short turn reminder goes at the end of this request only.
		const turn = block("conditor-turn");
		const users = messages.filter((m) => (m as { role?: string }).role === "user").length;
		if (turn && users > 2) messages = [...messages, { role: "user", content: [{ type: "text", text: turn }], timestamp: Date.now() }];
		return { messages };
	});
}
