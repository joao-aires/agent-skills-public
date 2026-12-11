"""Task board JSON service (standard library only)."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
TASKS = [
    {"id": 1, "title": "Write release notes", "status": "done"},
    {"id": 2, "title": "Fix login redirect", "status": "open"},
    {"id": 3, "title": "Review pricing change", "status": "open"},
    {"id": 4, "title": "Archive old boards", "status": "done"},
]


def list_tasks():
    return list(TASKS)


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/health":
            self._send(200, {"ok": True})
        elif url.path == "/tasks":
            self._send(200, {"tasks": list_tasks()})
        else:
            self._send(404, {"error": "not found"})

    def log_message(self, fmt, *args):
        log = ROOT / "logs" / "access.log"
        log.parent.mkdir(exist_ok=True)
        with log.open("a") as handle:
            handle.write("%s %s\n" % (self.command, self.path))


def serve(port=None):
    port = int(port or os.environ.get("PORT", "8765"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"serving on http://127.0.0.1:{server.server_address[1]}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    serve()
