from basics import total_items, label, is_free, same_list, parse_qty


def test_total_items():
    assert total_items(2, 3) == 5


def test_label():
    assert label(3) == "3 items"


def test_is_free_zero_float():
    assert is_free(0.0) is True


def test_same_list_equal_but_different():
    cart1 = ["milk", "eggs"]
    cart2 = ["milk", "eggs"]
    assert cart1 == cart2
    assert same_list(cart1, cart2) is False


def test_parse_qty():
    assert parse_qty("5") == 5
