"""Tests for challenges/level04_dicts_sets/ex07_group_anagrams.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex07_group_anagrams.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex07_group_anagrams import group_anagrams

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "words, expected",
    [
        ([], []),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["abc", "def"], [["abc"], ["def"]]),
        (["abc", "abcc"], [["abc"], ["abcc"]]),
        (["abc", "cab", "bca"], [["abc", "cab", "bca"]]),
        (["ab", "ba", "ab"], [["ab", "ba", "ab"]]),
        (["Ab", "bA", "ab"], [["Ab", "bA"], ["ab"]]),
        (["b", "a", "b"], [["b", "b"], ["a"]]),
        (["", "", "a"], [["", ""], ["a"]]),
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
    ],
)
def test_groups_anagrams_in_first_seen_group_order(words, expected):
    original = words.copy()
    assert group_anagrams(words) == expected
    assert words == original


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("listen", "silent", True),
        ("abc", "abcc", False),
        ("", "", True),
        ("Tea", "eat", False),
        ("a", "a", True),
    ],
)
def test_are_anagrams_stretch_goal(a, b, expected):
    from challenges.level04_dicts_sets.ex07_group_anagrams import are_anagrams

    assert are_anagrams(a, b) is expected
