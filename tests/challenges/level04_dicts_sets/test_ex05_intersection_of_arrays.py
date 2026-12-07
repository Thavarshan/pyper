"""Tests for challenges/level04_dicts_sets/ex05_intersection_of_arrays.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex05_intersection_of_arrays.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex05_intersection_of_arrays import intersection

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([], [1, 2], []),
        ([], [], []),
        ([1, 2, 3], [4, 5, 6], []),
        ([3, 1, 3, 2], [3, 1, 3, 2], [1, 2, 3]),
        ([1, 1, 1, 2], [1, 1, 2, 2], [1, 2]),
        ([-1, -2, 3], [-2, 3, 3], [-2, 3]),
        ([1, 2, 2, 1], [2, 2], [2]),
        ([4, 9, 5], [9, 4, 9, 8, 4], [4, 9]),
    ],
)
def test_returns_sorted_unique_intersection(left, right, expected):
    original_left, original_right = left.copy(), right.copy()
    result = intersection(left, right)
    assert result == expected
    assert isinstance(result, list)
    assert left == original_left
    assert right == original_right


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([], [], []),
        ([3, 1, 2], [2, 4], [1, 2, 3, 4]),
        ([1, 1], [1], [1]),
        ([-1, 0], [0, 2], [-1, 0, 2]),
    ],
)
def test_union_stretch_goal_returns_sorted_unique_values(left, right, expected):
    from challenges.level04_dicts_sets.ex05_intersection_of_arrays import union

    assert union(left, right) == expected


@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([], [1], []),
        ([3, 1, 2], [2, 4], [1, 3]),
        ([1, 1, 2], [3], [1, 2]),
        ([], [], []),
    ],
)
def test_difference_stretch_goal_returns_sorted_unique_values(left, right, expected):
    from challenges.level04_dicts_sets.ex05_intersection_of_arrays import difference

    assert difference(left, right) == expected
