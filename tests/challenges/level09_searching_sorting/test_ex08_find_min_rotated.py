"""Tests for challenges/level09_searching_sorting/ex08_find_min_rotated.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level09_searching_sorting/test_ex08_find_min_rotated.py -v
"""

import pytest

from challenges.level09_searching_sorting.ex08_find_min_rotated import find_min

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([42], 42),
        ([1, 2], 1),
        ([2, 1], 1),
        ([11, 13, 15, 17], 11),
        ([7, 0, 1, 2, 4, 5, 6], 0),
        ([1, 2, 4, 5, 6, 7, 0], 0),
        ([3, -5, -2, 0], -5),
    ],
)
def test_finds_minimum_in_rotated_and_unrotated_sorted_lists(nums, expected):
    original = nums.copy()
    assert find_min(nums) == expected
    assert nums == original


def test_empty_list_is_rejected():
    with pytest.raises(ValueError):
        find_min([])


def test_every_rotation_has_the_same_minimum():
    base = [-5, -2, 0, 3, 8, 11]
    for offset in range(len(base)):
        rotated = base[offset:] + base[:offset]
        original = rotated.copy()
        assert find_min(rotated) == min(base)
        assert rotated == original
