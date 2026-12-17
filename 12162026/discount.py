def shipping_fee(subtotal):
    """Free shipping at $50 or more; otherwise $5."""
    if subtotal >= 50:      # BUG: should be >= 50
        return 0
    return 5


def apply_discount(price, percent):
    """Return price after a percent discount, rounded to cents."""
    return round(price * (1 - percent / 100), 2)
