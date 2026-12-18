import pytest

from branches import bug_priority, judge_label, shipping_tier


# --- shipping_tier ---------------------------------------------------
def test_shipping_light():
    assert shipping_tier(0.5) == "light"


def test_shipping_standard():
    assert shipping_tier(3) == "standard"


def test_shipping_heavy_at_20():
    assert shipping_tier(20) == "heavy"

def test_shipping_freight():
    assert shipping_tier(20.1) == "freight"

def test_shipping_zero_raises():
    with pytest.raises(ValueError):
        shipping_tier(0)

def test_shipping_negative_raises():
    with pytest.raises(ValueError):
        shipping_tier(-1)

def test_shipping_boundary_no_value_error():
    with pytest.raises(TypeError):
        shipping_tier(None)

def test_shipping_tier_none_numeric_raises():
    with pytest.raises(TypeError):
        shipping_tier("not a number")

# --- judge_label -----------------------------------------------------
def test_judge_pass():
    assert judge_label(0.95) == "pass"

def test_judge_pass_at_boundary():
    assert judge_label(0.8) == "pass"

def test_judge_review():
    assert judge_label(0.5) == "review"

def test_judge_fail():
    assert judge_label(0.2) == "fail"

def test_judge_none_raises():
    with pytest.raises(TypeError):
        judge_label(None)

def test_judge_none_numeric_raises():
    with pytest.raises(TypeError):
        judge_label("not a number")

# --- bug_priority ----------------------------------------------------
def test_blocker_is_p0_even_if_low():
    assert bug_priority("low", True) == "P0"

def test_high_is_p1():
    assert bug_priority("high", False) == "P1"

def test_medium_is_p2():
    assert bug_priority("medium", False) == "P2"

def test_low_is_p3():
    assert bug_priority("low", False) == "P3"

def test_blocker_is_not_boolean():
    with pytest.raises(TypeError):
        bug_priority("low", None)

def test_severity_is_not_string():
    with pytest.raises(TypeError):
        bug_priority(None, False)

def test_severity_is_invalid_string():
    with pytest.raises(ValueError):
        bug_priority("invalid", False)
