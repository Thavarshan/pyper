"""Tests for challenges/level09_searching_sorting/ex03_bubble_sort.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex03_bubble_sort.py -v
"""

from dataclasses import dataclass, field
import random

import pytest

from challenges.level09_searching_sorting.ex03_bubble_sort import bubble_sort

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([7], [7]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([3, 1, 3, 1], [1, 1, 3, 3]),
        ([2.5, -1, 0], [-1, 0, 2.5]),
        (["pear", "apple", "orange"], ["apple", "orange", "pear"]),
    ],
)
def test_bubble_sort_orders_values_without_mutating_input(items, expected):
    original = items.copy()
    result = bubble_sort(items)
    assert result == expected
    assert result is not items
    assert items == original


def test_bubble_sort_is_stable_for_equal_keys():
    @dataclass(order=True)
    class Entry:
        score: int
        label: str = field(compare=False)

    items = [Entry(2, "first"), Entry(1, "middle"), Entry(2, "last")]
    result = bubble_sort(items)
    assert [item.label for item in result] == ["middle", "first", "last"]


def test_bubble_sort_matches_builtin_sort_for_deterministic_random_lists():
    rng = random.Random(0)
    for size in range(25):
        items = [rng.randint(-50, 50) for _ in range(size)]
        assert bubble_sort(items) == sorted(items)
