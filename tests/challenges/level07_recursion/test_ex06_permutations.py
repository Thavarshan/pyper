"""Tests for challenges/level07_recursion/ex06_permutations.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex06_permutations.py -v
"""

from itertools import permutations as std_permutations
import math

import pytest

from challenges.level07_recursion.ex06_permutations import permutations

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], [[]]),
        ([7], [[7]]),
        ([1, 2], [[1, 2], [2, 1]]),
        ([-1, 2], [[-1, 2], [2, -1]]),
    ],
)
def test_returns_all_permutations(nums, expected):
    assert {tuple(items) for items in permutations(nums)} == {
        tuple(items) for items in expected
    }


@pytest.mark.parametrize(
    "nums",
    [
        [],
        [1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5, 6],
        [-2, 0, 4, 5],
    ],
)
def test_permutation_count_uniqueness_and_members(nums):
    result = permutations(nums)
    assert len(result) == math.factorial(len(nums))
    assert len({tuple(items) for items in result}) == len(result)
    assert all(sorted(items) == sorted(nums) for items in result)
    assert {tuple(items) for items in result} == set(std_permutations(nums))


def test_permutations_returns_a_list_of_independent_lists():
    result = permutations([1, 2, 3])
    assert isinstance(result, list)
    assert all(isinstance(items, list) for items in result)
    assert len({id(items) for items in result}) == len(result)


def test_permutations_does_not_modify_input():
    nums = [3, 1, 2]
    original = nums.copy()
    permutations(nums)
    assert nums == original
