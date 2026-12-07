"""Tests for challenges/level04_dicts_sets/ex04_contains_duplicate.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex04_contains_duplicate.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex04_contains_duplicate import contains_duplicate

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "nums, expected",
    [
        ([], False),
        ([7], False),
        ([5, 5], True),
        ([-1, 0, 1, -1], True),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 1], True),
        ([1, 2, 3], False),
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
    ],
)
def test_detects_duplicate_values(nums, expected):
    original = nums.copy()
    result = contains_duplicate(nums)
    assert result is expected
    assert isinstance(result, bool)
    assert nums == original
