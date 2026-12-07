"""Tests for challenges/level07_recursion/ex05_subsets.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex05_subsets.py -v
"""

from itertools import combinations

import pytest

from challenges.level07_recursion.ex05_subsets import subsets

# Tests derived from the challenge rules and edge cases.


def _normalize_subsets(result):
    return sorted(tuple(sorted(subset)) for subset in result)


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], [[]]),
        ([5], [[], [5]]),
        ([0], [[], [0]]),
        ([-1, 0], [[], [-1], [-1, 0], [0]]),
    ],
)
def test_subsets_include_all_combinations(nums, expected):
    assert _normalize_subsets(subsets(nums)) == _normalize_subsets(expected)


@pytest.mark.parametrize("nums", [[], [1], [1, 2], [1, 2, 3], [-2, 0, 4]])
def test_subset_count_and_uniqueness_match_power_set_size(nums):
    result = subsets(nums)
    normalized = _normalize_subsets(result)
    assert len(result) == 2 ** len(nums)
    assert len(set(normalized)) == len(result)
    assert () in normalized
    assert tuple(sorted(nums)) in normalized
    expected = {
        tuple(sorted(combo))
        for size in range(len(nums) + 1)
        for combo in combinations(nums, size)
    }
    assert set(normalized) == expected


def test_subsets_returns_a_list_of_independent_lists():
    result = subsets([1, 2])
    assert isinstance(result, list)
    assert all(isinstance(subset, list) for subset in result)
    # Each inner list must be its own object, not aliases of one another.
    assert len({id(subset) for subset in result}) == len(result)


def test_subsets_does_not_modify_input():
    nums = [3, -1, 2]
    original = nums.copy()
    subsets(nums)
    assert nums == original
