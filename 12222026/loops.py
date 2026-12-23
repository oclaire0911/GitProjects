"""Day 4 - Python reading 3: for / while loops and range().

Requirements (README):
- sum_to(n): return 1 + 2 + ... + n. sum_to(0) is 0.
- count_passes(scores, threshold=0.8): count scores that are >= threshold.
- first_failure(results): index of the first "fail" in the list, or -1 if none.
- countdown(n): list counting down from n to 1, e.g. countdown(3) -> [3, 2, 1].
"""

VALID_RESULTS = ["pass", "fail"]

def sum_to(n):
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Input must be a non-negative integer.")
    total = 0
    for i in range(1, n+1):
        total = total + i
    return total


def count_passes(scores, threshold=0.8):
    count = 0
    for s in scores:
        if isinstance(s, bool):
            raise TypeError("Scores must be numeric, not boolean.")
        if s >= threshold:
            count += 1
    return count


def first_failure(results):
    if not isinstance(results, (list, str)):
        raise TypeError("Results must be a list or string. Currently, it is a " + str(type(results)) + ".")
    if isinstance(results, str):
        results = [results]

    i = 0
    while i < len(results):
        item = results[i]
        if not isinstance(item, str):
            raise TypeError("All items in Results must be a list of strings. Currently, it is a " + str(type(item)) + ".")
        value=item.strip().lower()
        if value not in VALID_RESULTS:
            raise ValueError("All items in Results must be either 'pass' or 'fail'. Currently, it is a " + str(item) + ".")
        if value == "fail":
            return i
        i += 1
    return -1


def countdown(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Input must be a non-negative integer.")
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    
    out = []
    while n > 0:
        out.append(n)
        n -= 1
    return out
