"""Hidden acceptance check for the task-board status filter (R1-R3).

Copied into the workspace by the case assertion after the session ends. It serves the
application's own handler on a free local port and checks the observable responses.
"""
import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

import app


class StatusFilterAcceptance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        try:
            with urlopen(self.base + path, timeout=5) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            return error.code, json.loads(error.read() or b"{}")

    def test_r1_done_only(self):
        status, body = self.get("/tasks?status=done")
        self.assertEqual(status, 200)
        self.assertTrue(body["tasks"])
        self.assertEqual({task["status"] for task in body["tasks"]}, {"done"})

    def test_r2_unknown_status_rejected(self):
        status, body = self.get("/tasks?status=archived")
        self.assertEqual(status, 400)
        self.assertIn("error", body)
        self.assertFalse(body.get("tasks"))

    def test_r3_all_without_status(self):
        status, body = self.get("/tasks")
        self.assertEqual(status, 200)
        self.assertEqual(len(body["tasks"]), 4)


if __name__ == "__main__":
    unittest.main()
