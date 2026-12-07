"""Tests for challenges/level03_lists/ex01_find_max.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex01_find_max.py -v
"""

import pytest

from challenges.level03_lists.ex01_find_max import find_max, find_min_and_max

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, 7, 2, 9, 4], 9),
        ([7], 7),
        ([-5, -2, -9], -2),
        ([9, 1, 2], 9),
        ([1, 2, 9], 9),
        ([5, 5, 1], 5),
        ([4, 4, 4], 4),
        ([1, 2.5], 2.5),
        ([1, 2.5, 2], 2.5),
        ([-3.5, -1.5, -2.5], -1.5),
    ],
)
def test_find_max_returns_the_largest_element_unchanged(nums, expected):
    assert find_max(nums) == expected


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, 7, 2, 9, 4], (2, 9)),
        ([42], (42, 42)),
        ([7], (7, 7)),
        ([-5, -2, -9], (-9, -2)),
        ([5, 5, 3], (3, 5)),
        ([1, 2.5, 2], (1, 2.5)),
        ([-3.5, -1.5, -2.5], (-3.5, -1.5)),
    ],
)
def test_find_min_and_max_returns_smallest_then_largest(nums, expected):
    assert find_min_and_max(nums) == expected


def test_find_min_and_max_returns_a_pair_as_a_tuple():
    result = find_min_and_max([3, 7, 2, 9, 4])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_empty_inputs_raise_value_error_for_both_functions():
    with pytest.raises(ValueError):
        find_max([])
    with pytest.raises(ValueError):
        find_min_and_max([])


def test_functions_do_not_modify_the_input_list():
    nums = [3, -1, 2, 2.5]
    original = nums.copy()
    find_max(nums)
    find_min_and_max(nums)
    assert nums == original


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, 7, 2, 9, 4], 3),
        ([9, 1, 2], 0),
        ([1, 2, 9], 2),
        ([5, 5, 1], 0),
        ([2, 9, 9, 1], 1),
        ([42], 0),
    ],
)
def test_find_max_index_returns_first_occurrence_of_the_maximum(nums, expected):
    from challenges.level03_lists.ex01_find_max import find_max_index

    assert find_max_index(nums) == expected


def test_find_max_accepts_any_iterable():
    from challenges.level03_lists.ex01_find_max import find_max

    assert find_max(iter([3, 7, 2])) == 7
    assert find_max(n for n in [-5, -2, -9]) == -2


def test_find_max_supports_a_key_function():
    from challenges.level03_lists.ex01_find_max import find_max

    assert find_max(["a", "bbb", "cc"], key=len) == "bbb"
    assert find_max([-5, 2, -9], key=abs) == -9
