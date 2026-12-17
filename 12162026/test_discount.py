import json
import pytest
from discount import shipping_fee, apply_discount
from pathlib import Path


def test_discount_10_percent():
    assert apply_discount(100, 10) == 90


def test_shipping_under_50():
    assert shipping_fee(49.99) == 5


def test_shipping_exactly_50():
    assert shipping_fee(50) == 0


@pytest.fixture
def coupons():
    path = Path(__file__).parent / "coupons.json"
    with open(path) as f:   # file does not exist
        return json.load(f)


def test_coupon_loaded(coupons):
    assert "SAVE10" in coupons
