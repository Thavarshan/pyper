"""Tests for challenges/level03_lists/ex07_move_zeroes.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex07_move_zeroes.py -v
"""

import pytest

from challenges.level03_lists.ex07_move_zeroes import move_zeroes

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "values, expected",
    [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
        ([1, 0, 0], [1, 0, 0]),
        ([], []),
        ([4, 2, 0, -1], [4, 2, -1, 0]),
        ([-1, 0, -2], [-1, -2, 0]),
        ([0, 1, 0, 0, 2], [1, 2, 0, 0, 0]),
        ([1, 0, 2, 0, 3], [1, 2, 3, 0, 0]),
        ([0, -1, 0, 2, -3], [-1, 2, -3, 0, 0]),
        ([0, 0, 1], [1, 0, 0]),
    ],
)
def test_moves_zeroes_to_the_end_stably_in_place(values, expected):
    original_length = len(values)
    original_id = id(values)
    result = move_zeroes(values)
    assert result is None
    assert values == expected
    assert len(values) == original_length
    assert id(values) == original_id


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "values, value, expected",
    [
        ([1, 0, 2, 0], 0, [1, 2, 0, 0]),
        ([1, 2, 1, 3], 1, [2, 3, 1, 1]),
        ([5, 5, 5], 5, [5, 5, 5]),
        ([1, 2, 3], 9, [1, 2, 3]),
        ([0, 1, 0], 0, [1, 0, 0]),
        ([], 0, []),
    ],
)
def test_move_value_to_end(values, value, expected):
    from challenges.level03_lists.ex07_move_zeroes import move_value_to_end

    original_id = id(values)
    result = move_value_to_end(values, value)
    assert result is None
    assert values == expected
    assert id(values) == original_id
