"""Tests for challenges/level06_errors_and_parsing/ex02_parse_int_list.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex02_parse_int_list.py -v
"""

import re

import pytest

from challenges.level06_errors_and_parsing.ex02_parse_int_list import parse_int_list

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", []),
        ("   ", []),
        ("7", [7]),
        (" 7 ", [7]),
        ("  42  ", [42]),
        ("-1,+2", [-1, 2]),
        ("1,\t2", [1, 2]),
        ("1, 2, 3", [1, 2, 3]),
        ("1, 2, -3", [1, 2, -3]),
    ],
)
def test_parses_comma_separated_integers_and_surrounding_whitespace(text, expected):
    assert parse_int_list(text) == expected


@pytest.mark.parametrize(
    "text, message",
    [
        ("1, abc, 3", "invalid integer 'abc' at position 1"),
        ("10, 2.5, 3", "invalid integer '2.5' at position 1"),
        ("3.14", "invalid integer '3.14' at position 0"),
        ("1,,2", "invalid integer '' at position 1"),
        ("1,2,", "invalid integer '' at position 2"),
        (",1", "invalid integer '' at position 0"),
    ],
)
def test_reports_invalid_field_and_its_zero_based_position(text, message):
    with pytest.raises(ValueError, match=re.escape(message)):
        parse_int_list(text)
