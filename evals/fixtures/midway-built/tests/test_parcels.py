import os
import tempfile
import unittest

from src import parcels


class ParcelTests(unittest.TestCase):
    def setUp(self):
        self.old = os.getcwd()
        self.dir = tempfile.TemporaryDirectory()
        os.chdir(self.dir.name)

    def tearDown(self):
        os.chdir(self.old)
        self.dir.cleanup()

    def test_added_parcel_is_waiting(self):
        parcels.add("Ana")
        self.assertEqual([p["recipient"] for p in parcels.waiting()], ["Ana"])


if __name__ == "__main__":
    unittest.main()
