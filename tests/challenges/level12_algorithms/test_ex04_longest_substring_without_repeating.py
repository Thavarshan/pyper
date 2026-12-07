"""Tests for challenges/level12_algorithms/ex04_longest_substring_without_repeating.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex04_longest_substring_without_repeating.py -v
"""

import random

import pytest

from challenges.level12_algorithms.ex04_longest_substring_without_repeating import (
    length_of_longest_substring,
)

# Tests derived from the challenge rules and edge cases.


def _brute_force_longest_substring(text):
    best = 0
    for start in range(len(text)):
        seen = set()
        for end in range(start, len(text)):
            if text[end] in seen:
                break
            seen.add(text[end])
            best = max(best, end - start + 1)
    return best


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", 0),
        ("a", 1),
        ("bbbbb", 1),
        ("abcdef", 6),
        ("aab", 2),
        ("abba", 2),
        ("a A a", 3),
        ("abcabcbb", 3),
        ("pwwkew", 3),
        (" ", 1),
        ("aA", 2),
    ],
)
def test_length_of_longest_substring_without_repeated_characters(text, expected):
    assert length_of_longest_substring(text) == expected


def test_length_matches_brute_force_on_random_strings():
    rng = random.Random(414)
    alphabet = "ab ABc1!"
    for _ in range(100):
        text = "".join(rng.choice(alphabet) for _ in range(rng.randrange(20)))
        assert length_of_longest_substring(text) == _brute_force_longest_substring(text)
