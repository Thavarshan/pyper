"""Tests for challenges/level09_searching_sorting/ex04_insertion_sort.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex04_insertion_sort.py -v
"""

from dataclasses import dataclass
import random

import pytest

from challenges.level09_searching_sorting.ex04_insertion_sort import insertion_sort

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "items, expected",
    [
        ([], []),
        ([7], [7]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([5, 5, 5], [5, 5, 5]),
        ([2, -1, 2, 0], [-1, 0, 2, 2]),
    ],
)
def test_insertion_sort_mutates_and_returns_none(items, expected):
    alias = items
    result = insertion_sort(items)
    assert result is None
    assert items == expected
    assert alias is items


def test_insertion_sort_is_stable_for_equal_keys():
    @dataclass
    class Entry:
        score: int
        label: str

        def __lt__(self, other):
            return self.score < other.score

    items = [Entry(2, "first"), Entry(1, "middle"), Entry(2, "last")]
    insertion_sort(items)
    assert [(item.score, item.label) for item in items] == [
        (1, "middle"),
        (2, "first"),
        (2, "last"),
    ]


def test_insertion_sort_matches_builtin_sort_for_deterministic_random_lists():
    rng = random.Random(1)
    for size in range(30):
        items = [rng.randint(-50, 50) for _ in range(size)]
        expected = sorted(items)
        assert insertion_sort(items) is None
        assert items == expected
