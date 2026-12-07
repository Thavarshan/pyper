"""Tests for challenges/level12_algorithms/ex05_maximum_subarray.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex05_maximum_subarray.py -v
"""

import random

import pytest

from challenges.level12_algorithms.ex05_maximum_subarray import max_subarray

# Tests derived from the challenge rules and edge cases.


def _brute_force_max_subarray(nums):
    best = nums[0]
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            best = max(best, total)
    return best


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([5], 5),
        ([-7], -7),
        ([0], 0),
        ([-3, -1, -2], -1),
        ([1, 2, 3], 6),
        ([5, -10, 1], 5),
        ([1, -10, 5], 5),
        ([-1, 0, -2], 0),
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ],
)
def test_finds_maximum_sum_of_contiguous_nonempty_subarray(nums, expected):
    assert max_subarray(nums) == expected


def test_empty_list_is_rejected():
    with pytest.raises(ValueError):
        max_subarray([])


def test_max_subarray_matches_brute_force_on_random_lists():
    rng = random.Random(505)
    for _ in range(100):
        nums = [rng.randint(-10_000, 10_000) for _ in range(rng.randrange(1, 20))]
        assert max_subarray(nums) == _brute_force_max_subarray(nums)


def test_max_subarray_does_not_modify_input():
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    original = nums.copy()
    max_subarray(nums)
    assert nums == original
