"""Tests for challenges/level09_searching_sorting/ex05_merge_sort.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex05_merge_sort.py -v
"""

from dataclasses import dataclass, field
import random

import pytest

from challenges.level09_searching_sorting.ex05_merge_sort import merge, merge_sort

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([], [], []),
        ([], [1, 2], [1, 2]),
        ([1, 2], [], [1, 2]),
        ([1, 2], [3, 4], [1, 2, 3, 4]),
        ([3, 4], [1, 2], [1, 2, 3, 4]),
        ([1, 2], [2, 3], [1, 2, 2, 3]),
    ],
)
def test_merge_combines_sorted_lists_and_keeps_duplicates(left, right, expected):
    original_left = left.copy()
    original_right = right.copy()
    result = merge(left, right)
    assert result == expected
    assert result is not left
    assert result is not right
    assert left == original_left
    assert right == original_right


def test_merge_prefers_items_from_left_on_ties():
    @dataclass(order=True)
    class Entry:
        score: int
        label: str = field(compare=False)

    left = [Entry(1, "left-a"), Entry(2, "left-b")]
    right = [Entry(2, "right-a"), Entry(3, "right-b")]
    result = merge(left, right)
    assert [item.label for item in result] == [
        "left-a",
        "left-b",
        "right-a",
        "right-b",
    ]


@pytest.mark.parametrize(
    "items",
    [[], [7], [2, 1], [1, 2, 3], [3, 2, 1], [5, 5, 5], [2, -1, 2, 0]],
)
def test_merge_sort_orders_values_without_mutating_input(items):
    original = items.copy()
    result = merge_sort(items)
    assert result == sorted(items)
    assert result is not items
    assert items == original


def test_merge_sort_is_stable_for_equal_keys():
    @dataclass(order=True)
    class Entry:
        score: int
        label: str = field(compare=False)

    items = [Entry(2, "first"), Entry(1, "middle"), Entry(2, "last")]
    original = items.copy()
    result = merge_sort(items)
    assert [item.label for item in result] == ["middle", "first", "last"]
    assert items == original


def test_merge_sort_matches_builtin_for_large_deterministic_random_input():
    rng = random.Random(2)
    items = [rng.randint(-100_000, 100_000) for _ in range(50_000)]
    assert merge_sort(items) == sorted(items)
