"""Tests for challenges/level03_lists/ex03_rotate_list.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex03_rotate_list.py -v
"""

import pytest

from challenges.level03_lists.ex03_rotate_list import rotate_right

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 2, 3, 4, 5], 0, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 7, [4, 5, 1, 2, 3]),
        ([1, 2, 3, 4, 5], 10, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 12, [4, 5, 1, 2, 3]),
        ([1, 2, 3], 4, [3, 1, 2]),
        ([1, 2, 3, 4, 5], -1, [2, 3, 4, 5, 1]),
        ([1, 2, 3, 4, 5], -5, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], -7, [3, 4, 5, 1, 2]),
        ([1, 2, 3, 4, 5], -12, [3, 4, 5, 1, 2]),
        ([1, 2], -1, [2, 1]),
        (["a", "b", "c"], 1, ["c", "a", "b"]),
        ([], 0, []),
        ([], 99, []),
        ([42], 7, [42]),
        ([42], -100, [42]),
    ],
)
def test_rotates_right_for_positive_negative_and_large_offsets(nums, k, expected):
    original = nums.copy()
    result = rotate_right(nums, k)
    assert result == expected
    assert result is not nums
    assert nums == original


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 2, 3, 4, 5], 0, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([1, 2, 3, 4, 5], 7, [4, 5, 1, 2, 3]),
        ([1, 2, 3, 4, 5], -1, [2, 3, 4, 5, 1]),
        ([1, 2, 3], 4, [3, 1, 2]),
        ([], 3, []),
        ([42], 5, [42]),
    ],
)
def test_rotate_right_in_place_mutates_and_returns_none(nums, k, expected):
    from challenges.level03_lists.ex03_rotate_list import rotate_right_in_place

    original_id = id(nums)
    result = rotate_right_in_place(nums, k)
    assert result is None
    assert nums == expected
    assert id(nums) == original_id
