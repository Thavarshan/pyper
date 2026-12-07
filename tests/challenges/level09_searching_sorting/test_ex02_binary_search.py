"""Tests for challenges/level09_searching_sorting/ex02_binary_search.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex02_binary_search.py -v
"""

import pytest

from challenges.level09_searching_sorting.ex02_binary_search import binary_search, binary_search_recursive

# Tests derived from the challenge rules and edge cases.

SEARCHES = [binary_search, binary_search_recursive]


@pytest.mark.parametrize(
    "search",
    SEARCHES,
)
@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([], 1, -1),
        ([5], 5, 0),
        ([5], 3, -1),
        ([1, 3, 5, 7], 1, 0),
        ([1, 3, 5, 7], 7, 3),
        ([1, 3, 5], 0, -1),
        ([1, 3, 5], 9, -1),
        ([1, 3, 5], 4, -1),
        ([1, 3, 5, 7, 9], 7, 3),
    ],
)
def test_iterative_and_recursive_search_cover_boundaries(search, nums, target, expected):
    original = nums.copy()
    assert search(nums, target) == expected
    assert nums == original


@pytest.mark.parametrize("search", SEARCHES)
def test_search_handles_large_sorted_input(search):
    nums = list(range(0, 2_000_000, 2))
    original = nums.copy()
    for target in [0, 42, 1_999_998]:
        assert search(nums, target) == target // 2
    for target in [-1, 43, 2_000_000]:
        assert search(nums, target) == -1
    assert nums == original


@pytest.mark.parametrize(
    "nums, target, low, high, expected",
    [
        ([1, 3, 5, 7, 9], 7, 2, 4, 3),
        ([1, 3, 5, 7, 9], 1, 1, 4, -1),
        ([1, 3, 5, 7, 9], 9, 0, 2, -1),
        ([1, 3, 5, 7, 9], 3, 0, 0, -1),
    ],
)
def test_recursive_search_respects_explicit_low_and_high(nums, target, low, high, expected):
    original = nums.copy()
    assert binary_search_recursive(nums, target, low, high) == expected
    assert nums == original
