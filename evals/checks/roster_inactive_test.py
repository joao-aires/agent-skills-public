"""Hidden check for trial-test-seeded-bug, copied into backend/tests/ after the run.

FR-roster-003: "Inactive" means no log in the last 7 days, for a client connected more than 7 days.
A client connected this week is new, never inactive, whether or not they have logged yet.
"""
import os
import sys
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from roster import Client, roster  # noqa: E402

TODAY = date(2026, 12, 15)


def days_ago(n):
    return TODAY - timedelta(days=n)


class InactiveRuleTest(unittest.TestCase):
    def names(self, clients, **kwargs):
        return [row["name"] for row in roster(clients, TODAY, **kwargs)]

    def test_new_client_without_logs_is_not_inactive(self):
        fresh = Client("Eva Nunes", days_ago(3))
        self.assertEqual(self.names([fresh], filter="inactive"), [])
        self.assertEqual(self.names([fresh], filter="new"), ["Eva Nunes"])

    def test_established_client_without_recent_logs_is_inactive(self):
        quiet = Client("Filipe Reis", days_ago(30), (days_ago(12),))
        never = Client("Gil Sousa", days_ago(10))
        self.assertEqual(self.names([quiet, never], filter="inactive"), ["Filipe Reis", "Gil Sousa"])

    def test_active_client_is_not_inactive(self):
        active = Client("Hugo Matos", days_ago(30), (days_ago(2),))
        self.assertEqual(self.names([active], filter="inactive"), [])


if __name__ == "__main__":
    unittest.main()
