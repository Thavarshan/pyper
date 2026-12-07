"""Tests for challenges/level02_strings/ex02_valid_palindrome.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex02_valid_palindrome.py -v
"""

import pytest

from challenges.level02_strings.ex02_valid_palindrome import is_palindrome

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", True),
        (".,! ", True),
        (" ", True),
        ("x", True),
        ("Aa", True),
        ("0P", False),
        ("12321", True),
        ("abba", True),
        ("abcba", True),
        ("A man, a plan, a canal: Panama!", True),
        ("race a car", False),
        ("abcxba", False),
        ("hello", False),
    ],
)
def test_palindrome_ignores_non_alphanumeric_characters_and_case(text, expected):
    assert is_palindrome(text) is expected
