"""Tests for challenges/level12_algorithms/ex03_three_sum.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex03_three_sum.py -v
"""

import random
from itertools import combinations

import pytest

from challenges.level12_algorithms.ex03_three_sum import three_sum

# Tests derived from the challenge rules and edge cases.


def _brute_force_three_sum(nums):
    triplets = {
        tuple(sorted(combo))
        for combo in combinations(nums, 3)
        if sum(combo) == 0
    }
    return [list(triplet) for triplet in sorted(triplets)]


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], []),
        ([1, 2], []),
        ([0, 1, 1], []),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),
        (
            [-4, -1, -1, 0, 1, 2, 3],
            [[-4, 1, 3], [-1, -1, 2], [-1, 0, 1]],
        ),
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
    ],
)
def test_returns_unique_sorted_zero_sum_triplets_in_contract_order(nums, expected):
    original = nums.copy()
    assert three_sum(nums) == expected
    assert nums == original


def test_three_sum_matches_brute_force_on_random_lists():
    rng = random.Random(123)
    for _ in range(100):
        nums = [rng.randint(-10, 10) for _ in range(rng.randrange(12))]
        assert three_sum(nums) == _brute_force_three_sum(nums)
