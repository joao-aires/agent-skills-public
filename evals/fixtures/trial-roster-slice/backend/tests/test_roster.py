import os
import sys
import unittest
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from roster import Client, empty_message, roster  # noqa: E402

TODAY = date(2026, 12, 15)


def days_ago(n):
    return TODAY - timedelta(days=n)


ANA = Client("Ana Silva", days_ago(60), (days_ago(1), days_ago(2), days_ago(3)), unread=1)
BRUNO = Client("Bruno Costa", days_ago(90), (days_ago(20),))
CARLA = Client("Carla Dias", days_ago(2), (days_ago(1),))
DIOGO = Client("Diogo Lopes", days_ago(120), (days_ago(10),), ended=True)
CLIENTS = [CARLA, BRUNO, DIOGO, ANA]


class RosterTest(unittest.TestCase):
    def names(self, **kwargs):
        return [row["name"] for row in roster(CLIENTS, TODAY, **kwargs)]

    def test_lists_connected_clients_by_name_without_ended(self):
        self.assertEqual(self.names(), ["Ana Silva", "Bruno Costa", "Carla Dias"])

    def test_row_fields(self):
        row = roster([ANA], TODAY)[0]
        self.assertEqual(row["last_log"], days_ago(1).isoformat())
        self.assertEqual(row["days_logged"], "3 de 7")
        self.assertEqual(row["unread"], 1)
        self.assertEqual(row["connected_on"], days_ago(60).isoformat())

    def test_search_by_name_ignores_case(self):
        self.assertEqual(self.names(search="bru"), ["Bruno Costa"])

    def test_filter_new(self):
        self.assertEqual(self.names(filter="new"), ["Carla Dias"])

    def test_filter_inactive(self):
        self.assertEqual(self.names(filter="inactive"), ["Bruno Costa"])

    def test_filter_unread(self):
        self.assertEqual(self.names(filter="unread"), ["Ana Silva"])

    def test_unknown_filter_is_rejected(self):
        with self.assertRaises(ValueError):
            roster(CLIENTS, TODAY, filter="risk")

    def test_empty_states(self):
        self.assertEqual(empty_message([], []), "Ainda não tem clientes ligados.")
        self.assertEqual(empty_message(CLIENTS, [], search="zé"), "Nenhum cliente corresponde à pesquisa.")


if __name__ == "__main__":
    unittest.main()
