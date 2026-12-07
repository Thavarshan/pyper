"""Tests for challenges/level10_data_structures/ex06_kth_largest.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex06_kth_largest.py -v
"""

import pytest

from challenges.level10_data_structures.ex06_kth_largest import find_kth_largest

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([3, 1, 2], 1, 3),
        ([3, 1, 2], 3, 1),
        ([5, 5, 5], 2, 5),
        ([-1, -5, -3], 2, -3),
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
        ([7], 1, 7),
        ([2, 1], 2, 1),
        ([10, 9, 8, 7, 6, 5], 3, 8),
        ([-1, -1, -2, -3], 2, -1),
        ([0], 1, 0),
    ],
)
def test_finds_kth_largest_counting_duplicates(nums, k, expected):
    original = nums.copy()
    assert find_kth_largest(nums, k) == expected
    assert nums == original


@pytest.mark.parametrize("nums, k", [([], 1), ([1, 2], 0), ([1, 2], -1), ([1, 2], 3)])
def test_invalid_k_or_empty_input_is_rejected(nums, k):
    with pytest.raises(ValueError):
        find_kth_largest(nums, k)


def test_large_input_is_not_mutated_and_handles_both_extremes():
    nums = list(range(1000))
    original = nums.copy()

    assert find_kth_largest(nums, 1) == 999
    assert find_kth_largest(nums, len(nums)) == 0
    assert nums == original


def test_stretch_kth_largest_stream_class_when_available():
    try:
        from challenges.level10_data_structures.ex06_kth_largest import KthLargest
    except ImportError:
        pytest.skip("optional stretch goal KthLargest is not implemented")

    stream = KthLargest(3, [4, 5, 8, 2])
    assert stream.add(3) == 4
    assert stream.add(5) == 5
    assert stream.add(10) == 5
    assert stream.add(9) == 8
    assert stream.add(4) == 8
