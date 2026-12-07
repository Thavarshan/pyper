"""Tests for challenges/level03_lists/ex04_second_largest.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex04_second_largest.py -v
"""

import pytest

from challenges.level03_lists.ex04_second_largest import second_largest

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, 1, 4, 1, 5, 9, 2, 6], 6),
        ([5, 5, 3], 3),
        ([9, 4, 4], 4),
        ([9, 4, 4, 4], 4),
        ([-1, -2, -3], -2),
        ([10, 20], 10),
        ([20, 10], 10),
        ([10, 10, 20, 20], 10),
        ([9, 1, 5], 5),
        ([1, 5, 9], 5),
        ([2, 1, 2], 1),
        ([3, 3, 2, 2, 1], 2),
        ([1.5, 2.5], 1.5),
        ([-1.5, -2.5], -2.5),
    ],
)
def test_returns_second_distinct_largest_value(nums, expected):
    original = nums.copy()
    assert second_largest(nums) == expected
    assert nums == original


@pytest.mark.parametrize("nums", [[], [7], [7, 7, 7], [4, 4], [-2, -2]])
def test_requires_at_least_two_distinct_values(nums):
    with pytest.raises(ValueError):
        second_largest(nums)


def test_result_is_strictly_smaller_than_the_maximum():
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    result = second_largest(nums)
    assert result < max(nums)


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([3, 1, 4, 1, 5, 9, 2, 6], 1, 9),
        ([3, 1, 4, 1, 5, 9, 2, 6], 2, 6),
        ([3, 1, 4, 1, 5, 9, 2, 6], 3, 5),
        ([5, 5, 3], 1, 5),
        ([5, 5, 3], 2, 3),
        ([-1, -2, -3], 2, -2),
        ([10, 20], 1, 20),
        ([10, 20], 2, 10),
        ([7, 7, 7], 1, 7),
    ],
)
def test_kth_largest_distinct(nums, k, expected):
    from challenges.level03_lists.ex04_second_largest import kth_largest_distinct

    assert kth_largest_distinct(nums, k) == expected


@pytest.mark.parametrize(
    "nums, k",
    [
        ([1, 2], 0),
        ([1, 2], 3),
        ([], 1),
        ([7, 7], 2),
        ([7, 7, 7], 2),
    ],
)
def test_kth_largest_distinct_rejects_out_of_range_k(nums, k):
    from challenges.level03_lists.ex04_second_largest import kth_largest_distinct

    with pytest.raises(ValueError):
        kth_largest_distinct(nums, k)
