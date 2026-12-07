"""Tests for challenges/level04_dicts_sets/ex02_two_sum.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex02_two_sum.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex02_two_sum import two_sum

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([1, 5, 9, 4], 5, [0, 3]),
        ([3, 3], 6, [0, 1]),
        ([0, 0], 0, [0, 1]),
        ([-3, 4, 3, 90], 0, [0, 2]),
        ([0, 4, 3, 0], 0, [0, 3]),
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
    ],
)
def test_returns_indices_of_two_distinct_values_with_target_sum(nums, target, expected):
    original = nums.copy()
    assert two_sum(nums, target) == expected
    assert nums == original


@pytest.mark.parametrize(
    "nums, target", [([], 5), ([5], 10), ([3, 4], 6), ([1, 2, 3], 100)]
)
def test_raises_when_no_pair_of_distinct_indices_sums_to_target(nums, target):
    original = nums.copy()
    with pytest.raises(ValueError):
        two_sum(nums, target)
    assert nums == original


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


def test_all_two_sums_stretch_goal_returns_every_pair():
    from challenges.level04_dicts_sets.ex02_two_sum import all_two_sums

    pairs = all_two_sums([1, 2, 3, 4], 5)
    assert {tuple(pair) for pair in pairs} == {(0, 3), (1, 2)}
