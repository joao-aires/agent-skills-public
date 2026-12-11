import unittest

import app


class ListTasksTest(unittest.TestCase):
    def test_lists_every_task(self):
        self.assertEqual(len(app.list_tasks()), 4)


if __name__ == "__main__":
    unittest.main()
