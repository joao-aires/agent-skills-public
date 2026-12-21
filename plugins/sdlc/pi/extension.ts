// Session bootstrap for Pi: adds the text in
// skills/system/references/session-bootstrap.md before the conversation on each request,
// so the agent starts software work with the Conditor activities, also after compaction.
// Set CONDITOR_BOOTSTRAP=off to drive activities by hand.
// The injection shape follows obra/superpowers' Pi extension (MIT).
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const TEXT_PATH = resolve(dirname(fileURLToPath(import.meta.url)), "../skills/system/references/session-bootstrap.md");
const MARKER = "<conditor-session>";
let cached: string | null | undefined;

function text(): string | null {
	if (cached === undefined) {
		try { cached = readFileSync(TEXT_PATH, "utf8").trim(); } catch { cached = null; }
	}
	return cached;
}

function carries(message: unknown): boolean {
	const content = (message as { content?: unknown }).content;
	if (typeof content === "string") return content.includes(MARKER);
	return Array.isArray(content) && content.some((p) => typeof p?.text === "string" && p.text.includes(MARKER));
}

export default function conditorSession(pi: any) {
	pi.on("context", async (event: { messages: unknown[] }) => {
		const body = text();
		if (process.env.CONDITOR_BOOTSTRAP === "off" || !body || event.messages.some(carries)) return;
		let at = 0;
		while ((event.messages[at] as { role?: string } | undefined)?.role === "compactionSummary") at += 1;
		const message = { role: "user", content: [{ type: "text", text: body }], timestamp: Date.now() };
		return { messages: [...event.messages.slice(0, at), message, ...event.messages.slice(at)] };
	});
}
