// Session bootstrap for Pi: adds a block of hooks/session-bootstrap.md before the
// conversation on each request, also after compaction: <conditor-session> when the
// nearest .conditor.md above the working folder switches the process on, with the short
// turn reminder at the end of each later request, otherwise <conditor-dormant>.
// CONDITOR_BOOTSTRAP=off sends nothing; CONDITOR_BOOTSTRAP=on acts as switched on.
// The injection shape follows obra/superpowers' Pi extension (MIT).
import { readFileSync, statSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const TEXT_PATH = resolve(dirname(fileURLToPath(import.meta.url)), "../hooks/session-bootstrap.md");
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

// On when the nearest .conditor.md, from the working folder up, does not say "process: off".
function switchedOn(): boolean {
	if (process.env.CONDITOR_BOOTSTRAP === "on") return true;
	let dir = resolve(process.cwd());
	for (;;) {
		const file = resolve(dir, ".conditor.md");
		try {
			if (statSync(file).isFile()) return !/^[ \t]*process:[ \t]*off[ \t]*\r?$/im.test(readFileSync(file, "utf8"));
		} catch { /* no marker here */ }
		const up = dirname(dir);
		if (up === dir) return false;
		dir = up;
	}
}

function carries(message: unknown, tag: string): boolean {
	const content = (message as { content?: unknown }).content;
	if (typeof content === "string") return content.includes(`<${tag}>`);
	return Array.isArray(content) && content.some((p) => typeof p?.text === "string" && p.text.includes(`<${tag}>`));
}

export default function conditorSession(pi: any) {
	pi.on("context", async (event: { messages: unknown[] }) => {
		const on = switchedOn();
		const tag = on ? "conditor-session" : "conditor-dormant";
		const body = block(tag);
		if (process.env.CONDITOR_BOOTSTRAP === "off" || !body) return;
		let messages = event.messages;
		if (!messages.some((m) => carries(m, tag))) {
			let at = 0;
			while ((messages[at] as { role?: string } | undefined)?.role === "compactionSummary") at += 1;
			const message = { role: "user", content: [{ type: "text", text: body }], timestamp: Date.now() };
			messages = [...messages.slice(0, at), message, ...messages.slice(at)];
		}
		// The short turn reminder goes at the end of this request only, from the second
		// message on: the count includes the block above.
		const turn = on ? block("conditor-turn") : null;
		const users = messages.filter((m) => (m as { role?: string }).role === "user").length;
		if (turn && users > 2) messages = [...messages, { role: "user", content: [{ type: "text", text: turn }], timestamp: Date.now() }];
		return { messages };
	});
}
