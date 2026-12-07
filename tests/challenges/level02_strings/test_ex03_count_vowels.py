"""Tests for challenges/level02_strings/ex03_count_vowels.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex03_count_vowels.py -v
"""

import pytest

from challenges.level02_strings.ex03_count_vowels import count_vowels, vowel_counts

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", 0),
        ("Hello World", 3),
        ("rhythm", 0),
        ("xyz", 0),
        ("123 !", 0),
        ("aeiou", 5),
        ("AEIOU aeiou", 10),
        ("ApPlE", 2),
        ("y", 0),
        ("a1 e!", 2),
        ("café", 1),
        ("é", 0),
    ],
)
def test_count_vowels_counts_only_a_e_i_o_u_case_insensitively(text, expected):
    assert count_vowels(text) == expected


def test_vowel_counts_contains_all_vowels_even_for_empty_input():
    assert vowel_counts("") == {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}


def test_vowel_counts_includes_zero_keys_for_absent_vowels():
    assert vowel_counts("Banana") == {"a": 3, "e": 0, "i": 0, "o": 0, "u": 0}


def test_vowel_counts_adds_uppercase_and_lowercase_together():
    assert vowel_counts("AEIOU aeiou") == {
        "a": 2,
        "e": 2,
        "i": 2,
        "o": 2,
        "u": 2,
    }


def test_vowel_counts_reports_per_vowel_totals_and_matches_total_count():
    text = "A boat, an apple!"
    counts = vowel_counts(text)
    assert counts == {"a": 4, "e": 1, "i": 0, "o": 1, "u": 0}
    assert sum(counts.values()) == count_vowels(text)
