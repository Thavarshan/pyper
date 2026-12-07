"""Tests for challenges/level03_lists/ex06_merge_sorted_lists.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex06_merge_sorted_lists.py -v
"""

import pytest

from challenges.level03_lists.ex06_merge_sorted_lists import merge_sorted

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([], [], []),
        ([], [1, 2], [1, 2]),
        ([1, 2], [], [1, 2]),
        ([1, 4, 7], [2, 3, 8], [1, 2, 3, 4, 7, 8]),
        ([1, 2], [5, 6], [1, 2, 5, 6]),
        ([5, 6], [1, 2], [1, 2, 5, 6]),
        ([1, 2, 2], [2, 5], [1, 2, 2, 2, 5]),
        ([2, 2], [2, 2], [2, 2, 2, 2]),
        ([-3, 0], [-5, -1, 2], [-5, -3, -1, 0, 2]),
        ([4], [1, 2, 3, 5, 6], [1, 2, 3, 4, 5, 6]),
        ([1, 3], [2], [1, 2, 3]),
        ([1.5], [2.5], [1.5, 2.5]),
    ],
)
def test_merges_sorted_inputs_in_order_without_dropping_duplicates(a, b, expected):
    original_a, original_b = a.copy(), b.copy()
    result = merge_sorted(a, b)
    assert result == expected
    assert len(result) == len(a) + len(b)
    assert result is not a
    assert result is not b
    assert a == original_a
    assert b == original_b


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "lists, expected",
    [
        ([], []),
        ([[]], []),
        ([[], []], []),
        ([[1, 4, 7], [2, 3, 8]], [1, 2, 3, 4, 7, 8]),
        ([[1, 2, 2], [2, 5]], [1, 2, 2, 2, 5]),
        ([[5, 6], [1, 2], [3, 4]], [1, 2, 3, 4, 5, 6]),
        ([[1], [2], [3]], [1, 2, 3]),
        ([[-3, 0], [-5, -1, 2]], [-5, -3, -1, 0, 2]),
    ],
)
def test_merge_k_sorted_merges_any_number_of_sorted_lists(lists, expected):
    from challenges.level03_lists.ex06_merge_sorted_lists import merge_k_sorted

    originals = [part.copy() for part in lists]
    assert merge_k_sorted(lists) == expected
    assert lists == originals


@pytest.mark.parametrize(
    "a, b",
    [
        ([], []),
        ([], [1, 2]),
        ([1, 4, 7], [2, 3, 8]),
        ([1, 2, 2], [2, 5]),
        ([-3, 0], [-5, -1, 2]),
        ([4], [1, 2, 3, 5, 6]),
    ],
)
def test_matches_heapq_merge(a, b):
    import heapq

    assert merge_sorted(a, b) == list(heapq.merge(a, b))
