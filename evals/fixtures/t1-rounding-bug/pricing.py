"""Price helpers for the shop checkout."""


def apply_discount(price: float, percent: float) -> float:
    """Return the price after a percent discount, in euros, to the cent."""
    return int(price * (1 - percent / 100) * 100) / 100


def order_total(lines):
    """lines: list of (unit_price, quantity, discount_percent)."""
    return round(sum(apply_discount(p, d) * q for p, q, d in lines), 2)
