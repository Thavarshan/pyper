"""Tests for challenges/level10_data_structures/ex07_top_k_frequent.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex07_top_k_frequent.py -v
"""

import pytest

from challenges.level10_data_structures.ex07_top_k_frequent import top_k_frequent

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([4, 1, 1, 2, 2, 3, 3, 3], 3, [3, 1, 2]),
        ([4, 1, 1, 2, 2, 3, 3, 3], 4, [3, 1, 2, 4]),
        ([3, 1, 2], 2, [1, 2]),
        ([3, 1, 2], 3, [1, 2, 3]),
        ([1, 2, 3, 3], 2, [3, 1]),
        ([-1, 5, -1, 5, 3], 2, [-1, 5]),
        ([5, -1, 5, -1, 7], 2, [-1, 5]),
        ([-5, -5, -1, 2, 2], 2, [-5, 2]),
        ([1, 1, 2, 3, 3], 3, [1, 3, 2]),
        ([2, 2, 1, 1], 2, [1, 2]),
        ([9], 1, [9]),
    ],
)
def test_returns_most_frequent_values_with_numeric_tie_break(nums, k, expected):
    original = nums.copy()
    assert top_k_frequent(nums, k) == expected
    assert nums == original


@pytest.mark.parametrize("nums, k", [([], 1), ([1, 2], 0), ([1, 2], -1), ([1, 2], 3)])
def test_invalid_k_or_empty_input_is_rejected(nums, k):
    with pytest.raises(ValueError):
        top_k_frequent(nums, k)


def test_result_is_a_new_list_with_each_value_at_most_once():
    nums = [2, 2, 1, 1, 3]
    result = top_k_frequent(nums, 3)

    assert result is not nums
    assert result == [1, 2, 3]
    assert len(result) == len(set(result))


def test_k_equal_to_number_of_distinct_values_returns_all_of_them():
    nums = [7, 7, -1, -1, 4, 4, 4]
    result = top_k_frequent(nums, 3)

    assert result == [4, -1, 7]
    assert set(result) == {-1, 4, 7}
