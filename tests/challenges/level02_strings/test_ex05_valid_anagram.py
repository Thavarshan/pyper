"""Tests for challenges/level02_strings/ex05_valid_anagram.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex05_valid_anagram.py -v
"""

import pytest

from challenges.level02_strings.ex05_valid_anagram import is_anagram

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "left, right, expected",
    [
        ("listen", "silent", True),
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("", "", True),
        ("abc", "abc", True),
        ("ab", "abc", False),
        ("aab", "abb", False),
        ("Aa", "aa", False),
        ("a 1", "1 a", True),
        ("a b", "ab", False),
        ("Dormitory", "dirtyroom", False),
    ],
)
def test_anagram_compares_exact_case_sensitive_character_counts(left, right, expected):
    assert is_anagram(left, right) is expected
