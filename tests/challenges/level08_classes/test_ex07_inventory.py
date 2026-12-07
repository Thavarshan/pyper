"""Tests for challenges/level08_classes/ex07_inventory.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex07_inventory.py -v
"""

import pytest

from challenges.level08_classes.ex07_inventory import Inventory, Item

# Tests derived from the challenge rules and edge cases.

def test_item_is_a_validated_dataclass():
    assert Item("a", 1, 1) == Item("a", 1, 1)
    assert "Item(name='a', price=1, quantity=1)" == repr(Item("a", 1, 1))


def test_item_allows_zero_price_and_zero_quantity():
    item = Item("freebie", 0, 0)
    assert item.price == 0
    assert item.quantity == 0


@pytest.mark.parametrize(
    "args, error",
    [
        (("", 1, 1), ValueError),
        ((" \t", 1, 1), ValueError),
        ((1, 1, 1), TypeError),
        (("x", -1, 1), ValueError),
        (("x", 1, -1), ValueError),
        (("x", "1", 1), TypeError),
        (("x", 1, 1.5), TypeError),
        (("x", True, 1), TypeError),
        (("x", 1, True), TypeError),
    ],
)
def test_item_rejects_invalid_field_values(args, error):
    with pytest.raises(error):
        Item(*args)


def test_inventory_merges_quantities_keeps_first_price_and_copies_items():
    inventory = Inventory()
    incoming = Item("apple", 0.5, 10)
    assert inventory.add_item(incoming) is None
    incoming.quantity = 99
    inventory.add_item(Item("apple", 9.99, 5))
    stored = inventory.get("apple")
    assert stored == Item("apple", 0.5, 15)
    assert stored is not incoming
    assert len(inventory) == 1


def test_inventory_rejects_non_item_and_gets_case_sensitive_names():
    inventory = Inventory()
    with pytest.raises(TypeError):
        inventory.add_item("apple")
    inventory.add_item(Item("Apple", 1, 1))
    assert inventory.get("apple") is None
    assert inventory.get("Apple") == Item("Apple", 1, 1)


def test_remove_item_checks_name_then_quantity_and_preserves_stock_on_error():
    inventory = Inventory()
    inventory.add_item(Item("apple", 1, 5))
    with pytest.raises(KeyError):
        inventory.remove_item("missing", 0)

    for quantity in [0, -1, 1.5, "1", 6]:
        with pytest.raises(ValueError):
            inventory.remove_item("apple", quantity)
        assert inventory.get("apple").quantity == 5


@pytest.mark.parametrize("qty", [0, -1, 1.5, "1"])
def test_remove_unknown_name_raises_key_error_before_validating_qty(qty):
    with pytest.raises(KeyError):
        Inventory().remove_item("missing", qty)


def test_remove_item_lowers_quantity_and_returns_none():
    inventory = Inventory()
    inventory.add_item(Item("apple", 1, 5))
    assert inventory.remove_item("apple", 2) is None
    assert inventory.get("apple").quantity == 3


def test_names_are_case_sensitive_and_counted_separately():
    inventory = Inventory()
    inventory.add_item(Item("apple", 1, 1))
    inventory.add_item(Item("Apple", 2, 2))
    assert len(inventory) == 2
    assert inventory.get("apple").quantity == 1
    assert inventory.get("Apple").quantity == 2


def test_removing_exact_stock_deletes_item():
    inventory = Inventory()
    inventory.add_item(Item("apple", 1, 5))
    inventory.remove_item("apple", 5)
    assert inventory.get("apple") is None
    assert len(inventory) == 0


def test_empty_inventory_totals_and_most_valuable_item():
    inventory = Inventory()
    assert len(inventory) == 0
    assert inventory.total_value() == 0
    assert inventory.most_valuable() is None


def test_total_value_low_stock_order_and_strict_threshold():
    inventory = Inventory()
    inventory.add_item(Item("pear", 0.75, 2))
    inventory.add_item(Item("apple", 0.5, 10))
    inventory.add_item(Item("banana", 1, 5))
    assert inventory.total_value() == pytest.approx(11.5)
    assert inventory.low_stock(5) == ["pear"]
    assert inventory.low_stock(6) == ["banana", "pear"]
    assert inventory.low_stock(1) == []


def test_most_valuable_uses_total_stock_value_and_alphabetical_tie_break():
    inventory = Inventory()
    inventory.add_item(Item("b", 2, 1))
    inventory.add_item(Item("a", 1, 2))
    assert inventory.most_valuable().name == "a"
    inventory.add_item(Item("c", 3, 2))
    assert inventory.most_valuable().name == "c"
