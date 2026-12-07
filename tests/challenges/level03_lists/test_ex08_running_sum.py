"""Tests for challenges/level03_lists/ex08_running_sum.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex08_running_sum.py -v
"""

import pytest

from challenges.level03_lists.ex08_running_sum import running_sum

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], []),
        ([5], [5]),
        ([0], [0]),
        ([1, 2, 3, 4], [1, 3, 6, 10]),
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        ([3, -1, 0, 2], [3, 2, 2, 4]),
        ([1, -1, -1], [1, 0, -1]),
        ([0, 0, 0], [0, 0, 0]),
        ([-1, -2, -3], [-1, -3, -6]),
        ([2, 3], [2, 5]),
    ],
)
def test_returns_prefix_sums(nums, expected):
    original = nums.copy()
    result = running_sum(nums)
    assert result == expected
    assert len(result) == len(nums)
    assert result is not nums
    assert nums == original


def test_last_element_equals_the_total_sum():
    nums = [1, 2, 3, 4]
    assert running_sum(nums)[-1] == sum(nums) == 10


def test_running_sum_handles_float_rounding():
    assert running_sum([0.1, 0.2]) == pytest.approx([0.1, 0.3])
    assert running_sum([1.5, -0.5, 2.25]) == pytest.approx([1.5, 1.0, 3.25])
    assert running_sum([1, 2.5, -0.5]) == pytest.approx([1, 3.5, 3.0])


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "prefix, i, j, expected",
    [
        ([0], 0, 0, 0),
        ([0, 1, 3, 6, 10], 0, 4, 10),
        ([0, 1, 3, 6, 10], 1, 3, 5),
        ([0, 1, 3, 6, 10], 0, 1, 1),
        ([0, 1, 3, 6, 10], 3, 4, 4),
        ([0, 1, 3, 6, 10], 2, 2, 0),
        ([0, -1, -3, -6], 1, 3, -5),
    ],
)
def test_range_sum_uses_the_prefix_list(prefix, i, j, expected):
    from challenges.level03_lists.ex08_running_sum import range_sum

    assert range_sum(prefix, i, j) == expected


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], []),
        ([5], [5]),
        ([1, 2, 3, 4], [1, 3, 6, 10]),
        ([3, -1, 0, 2], [3, 2, 2, 4]),
        ([-1, -2, -3], [-1, -3, -6]),
    ],
)
def test_running_sum_in_place_mutates_and_returns_none(nums, expected):
    from challenges.level03_lists.ex08_running_sum import running_sum_in_place

    original_id = id(nums)
    result = running_sum_in_place(nums)
    assert result is None
    assert nums == expected
    assert id(nums) == original_id


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], []),
        ([5], [5]),
        ([1, 3, 2, 5, 4], [1, 3, 3, 5, 5]),
        ([-5, -2, -9], [-5, -2, -2]),
        ([3, -1, 4], [3, 3, 4]),
        ([2, 2, 1], [2, 2, 2]),
        ([0, -1, 0], [0, 0, 0]),
    ],
)
def test_running_max_tracks_the_largest_value_seen_so_far(nums, expected):
    from challenges.level03_lists.ex08_running_sum import running_max

    assert running_max(nums) == expected
