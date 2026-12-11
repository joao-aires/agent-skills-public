import unittest

import app


class ListTasksTest(unittest.TestCase):
    def test_lists_every_task(self):
        self.assertEqual(len(app.list_tasks()), 4)

    def test_filters_done_tasks(self):
        self.assertEqual({t["status"] for t in app.list_tasks("done")}, {"done"})


if __name__ == "__main__":
    unittest.main()
