"""Tests for challenges/level06_errors_and_parsing/ex05_parse_duration.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex05_parse_duration.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex05_parse_duration import parse_duration, format_duration

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("2h", 7200),
        ("3m", 180),
        ("4s", 4),
        ("1h2m", 3720),
        ("1h2s", 3602),
        ("2m3s", 123),
        ("90m", 5400),
        ("3600s", 3600),
        ("100s", 100),
        ("05m", 300),
        ("0s", 0),
        ("0h0m0s", 0),
        ("1h2m3s", 3723),
        ("1h30m15s", 5415),
    ],
)
def test_parses_duration_units(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize(
    "seconds, expected",
    [
        (0, "0s"),
        (3600, "1h"),
        (3605, "1h5s"),
        (60, "1m"),
        (3723, "1h2m3s"),
        (5400, "1h30m"),
        (5415, "1h30m15s"),
        (7200, "2h"),
    ],
)
def test_formats_duration_without_zero_units(seconds, expected):
    assert format_duration(seconds) == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "15",
        "h",
        "1hm",
        "1h30",
        "5d",
        "5M",
        "30m1h",
        "1h1h",
        " 1h",
        "1h 30m",
        "1.5h",
        "-1s",
        "1H",
    ],
)
def test_rejects_malformed_duration_strings(text):
    with pytest.raises(ValueError):
        parse_duration(text)


def test_format_duration_rejects_negative_and_noninteger_seconds():
    with pytest.raises(ValueError):
        format_duration(-1)
    with pytest.raises(TypeError):
        format_duration(1.5)


@pytest.mark.parametrize("seconds", [True, False, "1"])
def test_format_duration_rejects_bool_and_non_int_types(seconds):
    with pytest.raises(TypeError):
        format_duration(seconds)


def test_format_and_parse_round_trip_over_many_values():
    assert all(parse_duration(format_duration(n)) == n for n in range(0, 10_000, 7))
