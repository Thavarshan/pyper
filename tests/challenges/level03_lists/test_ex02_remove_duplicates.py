"""Tests for challenges/level03_lists/ex02_remove_duplicates.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex02_remove_duplicates.py -v
"""

import pytest

from challenges.level03_lists.ex02_remove_duplicates import remove_duplicates

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([1, 2, 3], [1, 2, 3]),
        ([7, 7, 7], [7]),
        ([1, 2, 3, 4, 1], [1, 2, 3, 4]),
        (["x", "y", "x"], ["x", "y"]),
        ([3, 1, 3, 2, 1], [3, 1, 2]),
        (["b", "a", "b", "c"], ["b", "a", "c"]),
        ([(1, 2), (1, 2), (3,)], [(1, 2), (3,)]),
        ([2, 1, 2, 1, 3, 3], [2, 1, 3]),
        ([5], [5]),
    ],
)
def test_removes_repeated_items_and_keeps_first_occurrence_order(items, expected):
    result = remove_duplicates(items)
    assert result == expected
    assert result is not items


def test_remove_duplicates_does_not_modify_the_input():
    items = [1, 2, 1, "a", "a", (3, 4)]
    original = items.copy()
    remove_duplicates(items)
    assert items == original


def test_handles_a_large_input():
    items = [value % 1000 for value in range(100_000)]
    assert remove_duplicates(items) == list(range(1000))


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 3, 2, 1], [3, 2, 1]),
        ([1, 2, 2], [1, 2]),
        ([7, 7, 7], [7]),
        (["a", "b", "b"], ["a", "b"]),
    ],
)
def test_remove_duplicates_keep_last(items, expected):
    from challenges.level03_lists.ex02_remove_duplicates import (
        remove_duplicates_keep_last,
    )

    result = remove_duplicates_keep_last(items)
    assert result == expected
    assert result is not items


def test_remove_duplicates_keep_last_does_not_modify_the_input():
    from challenges.level03_lists.ex02_remove_duplicates import (
        remove_duplicates_keep_last,
    )

    items = [1, 2, 1]
    original = items.copy()
    remove_duplicates_keep_last(items)
    assert items == original


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([1, 2, 3], []),
        ([1, 1, 2, 2, 2], [1, 2]),
        ([3, 1, 3, 2, 1, 2], [3, 1, 2]),
        ([4, 4, 4], [4]),
        (["a", "b", "a", "c", "b"], ["a", "b"]),
    ],
)
def test_find_duplicates_returns_repeated_values_in_first_occurrence_order(
    items, expected
):
    from challenges.level03_lists.ex02_remove_duplicates import find_duplicates

    assert find_duplicates(items) == expected
