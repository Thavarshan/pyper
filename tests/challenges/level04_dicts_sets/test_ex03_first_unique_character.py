"""Tests for challenges/level04_dicts_sets/ex03_first_unique_character.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex03_first_unique_character.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex03_first_unique_character import first_unique_char

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", -1),
        ("z", 0),
        ("aabbcc", -1),
        ("aabbc", 4),
        ("aA", 0),
        ("aAa", 1),
        ("a a", 1),
        ("a!a", 1),
        ("a1a", 1),
        ("🙂a🙂", 1),
        ("leetcode", 0),
        ("loveleetcode", 2),
        ("abca", 1),
    ],
)
def test_returns_index_of_first_character_that_occurs_once(text, expected):
    assert first_unique_char(text) == expected


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", None),
        ("aabbcc", None),
        ("z", "z"),
        ("leetcode", "l"),
        ("loveleetcode", "v"),
    ],
)
def test_first_unique_char_value_stretch_goal_returns_the_character(text, expected):
    from challenges.level04_dicts_sets.ex03_first_unique_character import (
        first_unique_char_value,
    )

    assert first_unique_char_value(text) == expected
