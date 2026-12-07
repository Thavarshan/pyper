"""Tests for challenges/level09_searching_sorting/ex07_search_insert_position.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex07_search_insert_position.py -v
"""

from bisect import bisect_left
import random

import pytest

from challenges.level09_searching_sorting.ex07_search_insert_position import search_insert

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([], 5, 0),
        ([1, 3, 5], 0, 0),
        ([1, 3, 5], 9, 3),
        ([1, 3, 5], 1, 0),
        ([1, 3, 5], 5, 2),
        ([1, 3, 5], 4, 2),
        ([5], 3, 0),
        ([5], 5, 0),
        ([5], 8, 1),
        ([-5, -2, 0], -3, 1),
    ],
)
def test_search_insert_returns_leftmost_insertion_index(nums, target, expected):
    original = nums.copy()
    assert search_insert(nums, target) == expected
    assert nums == original


def test_search_insert_matches_bisect_and_preserves_sorted_order():
    rng = random.Random(4)
    for _ in range(50):
        values = rng.sample(range(-30, 31), rng.randrange(20))
        nums = sorted(values)
        target = rng.randint(-35, 35)
        original = nums.copy()
        index = search_insert(nums, target)
        assert index == bisect_left(nums, target)
        assert nums == original
        with_target = nums[:]
        with_target.insert(index, target)
        assert with_target == sorted(with_target)
