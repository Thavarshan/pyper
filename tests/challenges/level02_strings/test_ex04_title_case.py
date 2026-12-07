"""Tests for challenges/level02_strings/ex04_title_case.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex04_title_case.py -v
"""

import pytest

from challenges.level02_strings.ex04_title_case import title_case

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "sentence, expected",
    [
        ("of mice and men", "Of Mice and Men"),
        ("of mice AND men", "Of Mice and Men"),
        ("hELLO", "Hello"),
        ("the lord of the rings", "The Lord of the Rings"),
        ("a TALE   of two  cities", "A Tale of Two Cities"),
        ("the  old\tman", "The Old Man"),
        ("  the end  ", "The End"),
        ("", ""),
        ("   ", ""),
        ("hello", "Hello"),
        ("it's", "It's"),
        ("well-known", "Well-known"),
        ("(the", "(the"),
    ],
)
def test_title_case_normalizes_words_and_whitespace(sentence, expected):
    assert title_case(sentence) == expected


def test_first_and_last_words_are_capitalized_when_they_are_minor_words():
    assert title_case("of the") == "Of The"


def test_custom_minor_words_control_lowercase_words():
    assert title_case("the cat in the hat", frozenset({"cat"})) == "The cat In The Hat"
    assert title_case("war and peace", minor_words=frozenset()) == "War And Peace"
