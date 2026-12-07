"""Tests for challenges/level07_recursion/ex03_flatten_nested.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex03_flatten_nested.py -v
"""

import copy

import pytest

from challenges.level07_recursion.ex03_flatten_nested import depth, flatten

# Tests derived from the challenge rules and edge cases.


def test_flatten_handles_empty_flat_and_nested_lists():
    assert flatten([]) == []
    assert flatten([1, 2, 3]) == [1, 2, 3]
    assert flatten([1, [2, [3]], [[4]], []]) == [1, 2, 3, 4]
    assert flatten([[], [[]]]) == []
    assert flatten([[], [[]], [[], []]]) == []
    assert flatten([1, [2, [3, [4]]], 5]) == [1, 2, 3, 4, 5]


def test_flatten_does_not_flatten_strings_tuples_none_or_dicts():
    assert flatten(["ab", ("c", "d")]) == ["ab", ("c", "d")]
    assert flatten(["ab", ("c", "d"), [None]]) == ["ab", ("c", "d"), None]
    marker = {"key": "value"}
    assert flatten([marker, [1]]) == [marker, 1]


def test_flatten_returns_a_new_list_and_does_not_mutate_nested_input():
    nested = [1, [2, [3]], []]
    snapshot = copy.deepcopy(nested)
    result = flatten(nested)
    assert result == [1, 2, 3]
    assert result is not nested
    assert nested == snapshot


def test_flatten_returns_a_new_object_even_for_an_already_flat_list():
    original = [1, 2, 3]
    result = flatten(original)
    assert result == [1, 2, 3]
    assert result is not original


@pytest.mark.parametrize(
    "value, expected",
    [
        ([], 1),
        ([1, 2, 3], 1),
        ([1, [2, 3]], 2),
        (42, 0),
        (None, 0),
        ("hello", 0),
        ([1, [[[2]]], 3], 4),
        ([[[]]], 3),
        ([1, [2, [3, [4]]]], 4),
    ],
)
def test_depth_counts_nested_list_levels(value, expected):
    assert depth(value) == expected


def test_depth_does_not_mutate_its_input():
    nested = [1, [2, [3]], []]
    snapshot = copy.deepcopy(nested)
    depth(nested)
    assert nested == snapshot


def test_flatten_rejects_a_non_list_top_level_value():
    with pytest.raises(TypeError):
        flatten("not a list")
