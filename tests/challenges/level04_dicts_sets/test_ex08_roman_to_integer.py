"""Tests for challenges/level04_dicts_sets/ex08_roman_to_integer.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level04_dicts_sets/test_ex08_roman_to_integer.py -v
"""

import pytest

from challenges.level04_dicts_sets.ex08_roman_to_integer import roman_to_int

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "numeral, expected",
    [
        ("I", 1),
        ("V", 5),
        ("X", 10),
        ("L", 50),
        ("C", 100),
        ("D", 500),
        ("M", 1000),
        ("III", 3),
        ("IV", 4),
        ("IX", 9),
        ("XL", 40),
        ("XC", 90),
        ("CD", 400),
        ("CM", 900),
        ("VIII", 8),
        ("LX", 60),
        ("MMMCMXCIX", 3999),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
        ("IIII", 4),
        ("IC", 99),
        ("VV", 10),
        ("IL", 49),
    ],
)
def test_converts_valid_roman_numerals(numeral, expected):
    assert roman_to_int(numeral) == expected


@pytest.mark.parametrize("numeral", ["", "xiv", "MXQ", "XIZ", " X "])
def test_rejects_empty_lowercase_or_invalid_roman_numerals(numeral):
    with pytest.raises(ValueError):
        roman_to_int(numeral)


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "value, numeral",
    [
        (1, "I"),
        (4, "IV"),
        (9, "IX"),
        (40, "XL"),
        (90, "XC"),
        (400, "CD"),
        (900, "CM"),
        (58, "LVIII"),
        (1994, "MCMXCIV"),
        (3999, "MMMCMXCIX"),
    ],
)
def test_int_to_roman_stretch_goal(value, numeral):
    from challenges.level04_dicts_sets.ex08_roman_to_integer import int_to_roman

    assert int_to_roman(value) == numeral


def test_int_to_roman_stretch_goal_round_trips_with_roman_to_int():
    from challenges.level04_dicts_sets.ex08_roman_to_integer import int_to_roman

    for value in (1, 4, 9, 14, 40, 90, 400, 900, 1994, 3999):
        assert roman_to_int(int_to_roman(value)) == value
