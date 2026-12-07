"""Tests for challenges/level09_searching_sorting/ex01_linear_search.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex01_linear_search.py -v
"""

import pytest

from challenges.level09_searching_sorting.ex01_linear_search import find_all, linear_search

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "items, target, expected",
    [
        ([], 1, -1),
        ([5, 6, 7], 5, 0),
        ([5, 6, 7], 7, 2),
        ([5, 6, 7], 4, -1),
        ([4, 2, 7, 2], 2, 1),
        ([1, "1", None], None, 2),
        ([1.0], 1, 0),
    ],
)
def test_linear_search_returns_first_equal_item_index(items, target, expected):
    original = items.copy()
    assert linear_search(items, target) == expected
    assert items == original


@pytest.mark.parametrize(
    "items, target, expected",
    [
        ([], 1, []),
        ([5, 6, 7], 6, [1]),
        ([4, 2, 7, 2], 2, [1, 3]),
        ([2, 2, 2], 2, [0, 1, 2]),
        (["a", "b", "a"], "a", [0, 2]),
        ([1, "1", None], None, [2]),
        ([1, 2], 9, []),
    ],
)
def test_find_all_returns_every_matching_index_in_order(items, target, expected):
    original = items.copy()
    assert find_all(items, target) == expected
    assert items == original
