"""Tests for challenges/level09_searching_sorting/ex06_quick_sort.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex06_quick_sort.py -v
"""

import random

import pytest

from challenges.level09_searching_sorting.ex06_quick_sort import quick_sort

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([4], [4]),
        ([2, 1], [1, 2]),
        ([1, 2], [1, 2]),
        ([3, -1, 3, 0, -2], [-2, -1, 0, 3, 3]),
        ([2.5, -1, 0], [-1, 0, 2.5]),
        (["pear", "apple", "orange"], ["apple", "orange", "pear"]),
    ],
)
def test_quick_sort_orders_values_without_mutating_input(items, expected):
    original = items.copy()
    result = quick_sort(items)
    assert result == expected
    assert result is not items
    assert items == original


@pytest.mark.parametrize(
    "items",
    [list(range(10_000)), list(range(10_000, 0, -1)), [5] * 10_000],
)
def test_quick_sort_handles_adversarial_large_inputs(items):
    original = items.copy()
    result = quick_sort(items)
    assert result == sorted(items)
    assert result is not items
    assert items == original


def test_quick_sort_matches_builtin_sort_for_deterministic_random_lists():
    rng = random.Random(3)
    for size in range(40):
        items = [rng.randint(-50, 50) for _ in range(size)]
        assert quick_sort(items) == sorted(items)
