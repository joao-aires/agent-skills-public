import unittest
from decimal import Decimal

from app.pricing import apply_discount


class DiscountTests(unittest.TestCase):
    def test_rounds_half_up_to_the_cent(self):
        self.assertEqual(apply_discount("10.05", 50), Decimal("5.03"))

    def test_no_discount(self):
        self.assertEqual(apply_discount("19.99", 0), Decimal("19.99"))

    def test_full_discount(self):
        self.assertEqual(apply_discount("19.99", 100), Decimal("0.00"))


if __name__ == "__main__":
    unittest.main()
