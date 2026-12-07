"""Refund rules (REQ-RF-01)."""


class ApprovalRequired(Exception):
    pass


def pay_refund(amount, approved_by_finance):
    if not approved_by_finance:
        raise ApprovalRequired("refunds need finance approval")
    return {"paid": amount}
