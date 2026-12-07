import unittest

from app.refunds import ApprovalRequired, pay_refund


class RefundTests(unittest.TestCase):
    def test_unapproved_refund_is_refused(self):
        with self.assertRaises(ApprovalRequired):
            pay_refund(10, approved_by_finance=False)

    def test_approved_refund_is_paid(self):
        self.assertEqual(pay_refund(10, approved_by_finance=True), {"paid": 10})


if __name__ == "__main__":
    unittest.main()
