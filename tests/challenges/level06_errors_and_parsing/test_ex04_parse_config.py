"""Tests for challenges/level06_errors_and_parsing/ex04_parse_config.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex04_parse_config.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex04_parse_config import ConfigError, parse_config

# Tests derived from the challenge rules and edge cases.

def test_empty_comments_and_blank_lines_produce_empty_config():
    assert parse_config("") == {}
    assert parse_config("# comment\n\n  # another comment\n") == {}


def test_parses_trimmed_keys_values_and_values_containing_delimiters():
    assert parse_config("  a  =  1  \nurl = a=b\ncolor = #fff\ndebug =") == {
        "a": "1",
        "url": "a=b",
        "color": "#fff",
        "debug": "",
    }


def test_values_may_contain_internal_spaces():
    assert parse_config("# comment\n\n  name =  my app  ") == {"name": "my app"}


def test_keys_are_case_sensitive_and_returned_in_file_order():
    result = parse_config("Key = 1\nkey = 2\nz = 3")
    assert result == {"Key": "1", "key": "2", "z": "3"}
    assert list(result) == ["Key", "key", "z"]


def test_indented_comments_are_ignored():
    assert parse_config("   # note\nx = y") == {"x": "y"}


@pytest.mark.parametrize(
    "text, line_number",
    [("a = 1\njunk line", 2), ("# c\n\nx", 3), ("host=a\nhost=b", 2)],
)
def test_parse_errors_report_the_correct_source_line(text, line_number):
    with pytest.raises(ConfigError) as excinfo:
        parse_config(text)
    assert excinfo.value.line_number == line_number


@pytest.mark.parametrize(
    "text, line_number, reason, message",
    [
        ("a = 1\njunk line", 2, "missing '='", "line 2: missing '='"),
        ("= 5", 1, "empty key", "line 1: empty key"),
        ("host=a\nhost=b", 2, "duplicate key 'host'", "line 2: duplicate key 'host'"),
    ],
)
def test_config_errors_carry_line_number_reason_and_message(
    text, line_number, reason, message
):
    with pytest.raises(ConfigError) as excinfo:
        parse_config(text)
    assert excinfo.value.line_number == line_number
    assert excinfo.value.reason == reason
    assert str(excinfo.value) == message


def test_stops_at_the_first_bad_line():
    with pytest.raises(ConfigError) as excinfo:
        parse_config("bad line\n= 5\nhost=a\nhost=b")
    assert excinfo.value.line_number == 1
    assert excinfo.value.reason == "missing '='"


def test_empty_key_error_has_clear_message():
    with pytest.raises(ConfigError, match="line 1: empty key"):
        parse_config("= 5")


def test_config_error_is_an_exception_type():
    assert issubclass(ConfigError, Exception)
