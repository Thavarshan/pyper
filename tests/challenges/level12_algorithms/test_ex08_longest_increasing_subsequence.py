"""Tests for challenges/level12_algorithms/ex08_longest_increasing_subsequence.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex08_longest_increasing_subsequence.py -v
"""

import random
from itertools import combinations

import pytest

from challenges.level12_algorithms.ex08_longest_increasing_subsequence import (
    length_of_lis,
)

# Tests derived from the challenge rules and edge cases.


def _brute_force_length_of_lis(nums):
    best = 0
    for size in range(1, len(nums) + 1):
        for combo in combinations(nums, size):
            if all(combo[i] < combo[i + 1] for i in range(len(combo) - 1)):
                best = max(best, size)
    return best


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], 0),
        ([5], 1),
        ([7, 7, 7, 7], 1),
        ([1, 2, 3, 4], 4),
        ([4, 3, 2, 1], 1),
        ([-5, -3, -4, -1], 3),
        ([9, 1, 2, 3, 0], 3),
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
    ],
)
def test_returns_length_of_strictly_increasing_subsequence(nums, expected):
    assert length_of_lis(nums) == expected


def test_length_of_lis_matches_brute_force_on_random_lists():
    rng = random.Random(808)
    for _ in range(100):
        nums = [rng.randint(-5, 5) for _ in range(rng.randrange(9))]
        assert length_of_lis(nums) == _brute_force_length_of_lis(nums)


def test_length_of_lis_does_not_modify_input():
    nums = [10, 9, 2, 5, 3, 7, 101, 18]
    original = nums.copy()
    length_of_lis(nums)
    assert nums == original
