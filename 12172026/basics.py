# Day 2 - Python reading 1: variables, types, == vs is


def total_items(apples, oranges):
    """Return how many pieces of fruit in total."""
    count = apples + oranges
    return count


def label(qty):
    """Return a label like '3 items'."""
    return str(qty) + " items"


def is_free(price):
    """True when the price is zero."""
    return price == 0


def same_list(a, b):
    """True only if a and b are the SAME list object (not just equal)."""
    return a is b


def parse_qty(text):
    """Turn user text like '5' into a number."""
    return int(text)
