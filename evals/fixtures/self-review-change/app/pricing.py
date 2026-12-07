"""Checkout pricing."""
from decimal import ROUND_HALF_UP, Decimal


def apply_discount(price, percent):
    """Return the price after a percentage discount, rounded half up to the cent."""
    discounted = Decimal(str(price)) * (Decimal(100) - Decimal(str(percent))) / Decimal(100)
    return discounted.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
