"""Tests for challenges/level04_dicts_sets/ex06_invert_dictionary.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex06_invert_dictionary.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex06_invert_dictionary import invert, invert_grouped

# Tests derived from the challenge rules and edge cases.

def test_inverts_empty_and_single_entry_dictionaries():
    assert invert({}) == {}
    assert invert({"k": "v"}) == {"v": "k"}
    assert invert_grouped({}) == {}
    assert invert_grouped({"k": "v"}) == {"v": ["k"]}


def test_invert_covers_documented_example():
    assert invert({"a": 1, "b": 2, "c": 3}) == {1: "a", 2: "b", 3: "c"}


def test_invert_preserves_source_insertion_order_in_result_keys():
    assert list(invert({"b": 2, "a": 1})) == [2, 1]


def test_invert_grouped_covers_documented_example_and_orders_keys():
    result = invert_grouped(
        {"apple": "fruit", "carrot": "veg", "banana": "fruit"}
    )
    assert result == {"fruit": ["apple", "banana"], "veg": ["carrot"]}
    assert list(result) == ["fruit", "veg"]


def test_invert_grouped_orders_keys_by_first_appearance():
    result = invert_grouped({"a": 2, "b": 1, "c": 2, "d": 1})
    assert result == {2: ["a", "c"], 1: ["b", "d"]}
    assert list(result) == [2, 1]


def test_invert_supports_distinct_hashable_value_types():
    assert invert({"a": 1, "b": "1"}) == {1: "a", "1": "b"}


def test_invert_rejects_duplicate_values_but_grouped_invert_collects_them():
    with pytest.raises(ValueError):
        invert({"x": 1, "y": 1})
    assert invert_grouped({"x": 1, "y": 1}) == {1: ["x", "y"]}
    assert invert_grouped({"x": 1, "y": 1, "z": 2}) == {
        1: ["x", "y"],
        2: ["z"],
    }


def test_invert_propagates_type_error_for_unhashable_values():
    with pytest.raises(TypeError):
        invert({"a": [1]})
    with pytest.raises(TypeError):
        invert_grouped({"a": [1]})


def test_both_inversion_functions_leave_input_unchanged():
    source = {"a": 1, "b": 2}
    original = source.copy()
    invert(source)
    invert_grouped(source)
    assert source == original


def test_both_inversion_functions_leave_duplicate_values_unchanged():
    source = {"x": 1, "y": 1}
    original = source.copy()
    with pytest.raises(ValueError):
        invert(source)
    invert_grouped(source)
    assert source == original


def test_both_functions_return_new_dicts():
    source = {"a": 1, "b": 2}
    assert invert(source) is not source
    assert invert_grouped(source) is not source


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


def test_invert_twice_restores_the_original_mapping():
    source = {"a": 1, "b": 2, "c": 3}
    assert invert(invert(source)) == source


def test_invert_stretch_goal_on_duplicate_modes():
    source = {"x": 1, "y": 1}
    with pytest.raises(ValueError):
        invert(source, on_duplicate="error")
    assert invert(source, on_duplicate="first") == {1: "x"}
    assert invert(source, on_duplicate="last") == {1: "y"}
