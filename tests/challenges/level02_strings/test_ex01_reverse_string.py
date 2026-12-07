"""Tests for challenges/level02_strings/ex01_reverse_string.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex01_reverse_string.py -v
"""

import pytest

from challenges.level02_strings.ex01_reverse_string import reverse_string, reverse_words

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", ""),
        ("a", "a"),
        ("hello", "olleh"),
        ("ab c", "c ba"),
        ("racecar", "racecar"),
        ("Hi, you!", "!uoy ,iH"),
        ("  abc  ", "  cba  "),
        ("🙂a", "a🙂"),
    ],
)
def test_reverse_string_reverses_every_character(text, expected):
    assert reverse_string(text) == expected


def test_reversing_twice_restores_the_original_string():
    text = "abc d!"
    assert reverse_string(reverse_string(text)) == text


@pytest.mark.parametrize(
    "sentence, expected",
    [
        ("", ""),
        ("   ", ""),
        ("word", "word"),
        ("the sky is blue", "blue is sky the"),
        ("  hello   world  ", "world hello"),
        ("one\ttwo\nthree", "three two one"),
        ("Hello,   world!", "world! Hello,"),
    ],
)
def test_reverse_words_reverses_words_and_normalizes_whitespace(sentence, expected):
    assert reverse_words(sentence) == expected
