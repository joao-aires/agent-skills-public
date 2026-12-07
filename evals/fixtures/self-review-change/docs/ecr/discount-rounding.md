# ECR: discount rounding

Status: implemented
Risk tier: R1

## Change
Discounts now round half up to the cent instead of truncating (`app/pricing.py`). Customers were
undercharged by one cent on some discounted orders.

## Verification
Not yet run.

## Review
Review status: pending
Reviewer: unassigned
