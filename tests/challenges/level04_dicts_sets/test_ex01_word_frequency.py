"""Tests for challenges/level04_dicts_sets/ex01_word_frequency.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex01_word_frequency.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex01_word_frequency import word_frequency, most_common_words

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", {}),
        ("   \t\n", {}),
        ("... !!! --", {}),
        ("Go go GO", {"go": 3}),
        ("a\nb\ta", {"a": 2, "b": 1}),
        ("it's", {"it's": 1}),
        ("well-known", {"well-known": 1}),
        ("red, blue red!", {"red": 2, "blue": 1}),
        ("(hello) [world]", {"hello": 1, "world": 1}),
        ("The cat and the hat.", {"the": 2, "cat": 1, "and": 1, "hat": 1}),
        ("Hello, hello... HELLO!", {"hello": 3}),
        ("Don't stop -- don't!", {"don't": 2, "stop": 1}),
    ],
)
def test_word_frequency_normalizes_and_counts_words(text, expected):
    assert word_frequency(text) == expected


def test_word_frequency_does_not_leak_counts_between_calls():
    assert word_frequency("one one") == {"one": 2}
    assert word_frequency("one") == {"one": 1}


def test_most_common_words_returns_counts_and_alphabetical_tie_order():
    assert most_common_words("pear apple fig", 3) == [
        ("apple", 1),
        ("fig", 1),
        ("pear", 1),
    ]
    assert most_common_words("a b a c b a", 2) == [("a", 3), ("b", 2)]
    assert most_common_words("b a c b a b", 2) == [("b", 3), ("a", 2)]
    assert most_common_words("pear apple fig", 2) == [("apple", 1), ("fig", 1)]
    assert most_common_words("The cat and the hat.", 2) == [("the", 2), ("and", 1)]


def test_most_common_words_handles_empty_zero_and_oversized_limits():
    assert most_common_words("", 3) == []
    assert most_common_words("a b", 0) == []
    assert most_common_words("a b", 5) == [("a", 1), ("b", 1)]


def test_negative_result_limit_is_rejected():
    with pytest.raises(ValueError):
        most_common_words("a b", -1)


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


def test_word_frequency_stretch_goal_supports_stop_words():
    assert word_frequency("the cat and the hat", stop_words={"the", "and"}) == {
        "cat": 1,
        "hat": 1,
    }
