"""Tests for challenges/level06_errors_and_parsing/ex07_parse_csv_line.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex07_parse_csv_line.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex07_parse_csv_line import parse_csv_line

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "line, expected",
    [
        ("a,b", ["a", "b"]),
        ("name,age,city", ["name", "age", "city"]),
        ("a, b", ["a", " b"]),
        ("", [""]),
        (",", ["", ""]),
        ("a,", ["a", ""]),
        ("a,,c", ["a", "", "c"]),
        ('"a,b",c', ["a,b", "c"]),
        ('"Smith, John",42,"New York"', ["Smith, John", "42", "New York"]),
        ('"x""y"', ['x"y']),
        ('""', [""]),
        ('"",""', ["", ""]),
        ('ab"c,d', ['ab"c', "d"]),
        ('x,"q"', ["x", "q"]),
        ('"q",x', ["q", "x"]),
        ('"q",', ["q", ""]),
        ('a,"say ""hi"" now",c', ["a", 'say "hi" now', "c"]),
    ],
)
def test_parses_csv_fields_according_to_quoting_rules(line, expected):
    assert parse_csv_line(line) == expected


@pytest.mark.parametrize("line", ['"abc', '"oops,1', '"a"b,c', '"a"x', '"a""', '"abc"def'])
def test_rejects_unclosed_quotes_and_junk_after_closing_quote(line):
    with pytest.raises(ValueError):
        parse_csv_line(line)


def test_unterminated_quote_error_has_documented_message():
    with pytest.raises(ValueError, match="unterminated quoted field"):
        parse_csv_line('"oops,1')
