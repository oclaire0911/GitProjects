import pytest
from loops import sum_to, count_passes, first_failure, countdown

#-- test sum_to(n): return 1 + 2 + ... + n. sum_to(0) is 0.
def test_sum_to_five():
    assert sum_to(5) == 15

def test_sum_to_zero():
    assert sum_to(0) == 0

def test_sum_to_negative():
    with pytest.raises(ValueError):
        sum_to(-1)

def test_sum_to_float():
    with pytest.raises(TypeError):
        sum_to(3.5)

def test_sum_to_bool():
    with pytest.raises(TypeError):
        sum_to(True)

#-- test count_passes(scores, threshold=0.8): count scores that are >= threshold.
def test_count_passes_mixed():
    assert count_passes([0.9, 0.8, 0.5]) == 2


def test_count_passes_empty():
    assert count_passes([]) == 0

def test_count_passes_different_threshold():
    assert count_passes([0.9, 0.8, 0.5], threshold=0.6) == 2

def test_count_passes_list_with_bool():
    with pytest.raises(TypeError):
        count_passes([0.9, True, 0.5])

#-- test first_failure(results): index of the first "fail" in the list, or -1 if none.
def test_first_failure_found():
    assert first_failure(["pass", "pass", "fail", "pass"]) == 2


def test_first_failure_none():
    assert first_failure(["pass"]) == -1

def test_first_failure_char_fail():
    assert first_failure("fail") == 0

def test_first_failure_char_typo():
    with pytest.raises(ValueError):
        first_failure("fali")

def test_first_failure_invalid_type():
    with pytest.raises(TypeError):
        first_failure(123)

def test_first_failure_invalid_item_type():
    with pytest.raises(TypeError):
        first_failure(["pass", 123, "fail"])

def test_first_failure_invalid_item_value():
    with pytest.raises(ValueError):
        first_failure(["pass", "unknown", "fail"])

#-- test countdown(n): list counting down from n to 1, e.g. countdown(3) -> [3, 2, 1].
def test_countdown_three():
    assert countdown(3) == [3, 2, 1]

def test_countdown_zero():
    assert countdown(0) == []

def test_countdown_negative():
    with pytest.raises(ValueError):
        countdown(-1)

def test_countdown_bool():
    with pytest.raises(TypeError):
        countdown(True)

def test_countdown_float():
    with pytest.raises(TypeError):
        countdown(3.5)