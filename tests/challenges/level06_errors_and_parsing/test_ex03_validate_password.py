"""Tests for challenges/level06_errors_and_parsing/ex03_validate_password.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex03_validate_password.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex03_validate_password import validate_password, is_strong

# Tests derived from the challenge rules and edge cases.

RULES_IN_ORDER = ["too_short", "no_uppercase", "no_lowercase", "no_digit", "no_symbol"]


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Abcdef1!", []),
        ("Abcdef1! ", []),
        ("", RULES_IN_ORDER),
        ("Abcde1!", ["too_short"]),
        ("Abcdef1!", []),
        ("abcdef1!", ["no_uppercase"]),
        ("ABCDEF1!", ["no_lowercase"]),
        ("Abcdefg!", ["no_digit"]),
        ("Abcdefg1", ["no_symbol"]),
        ("Abcdefg1 ", ["no_symbol"]),
        ("PASSWORD123", ["no_lowercase", "no_symbol"]),
        ("abc", ["too_short", "no_uppercase", "no_digit", "no_symbol"]),
    ],
)
def test_validate_password_reports_every_failed_rule_in_order(password, expected):
    assert validate_password(password) == expected


@pytest.mark.parametrize("password", [None, 12345678])
def test_password_functions_reject_non_string_inputs(password):
    with pytest.raises(TypeError):
        validate_password(password)
    with pytest.raises(TypeError):
        is_strong(password)


@pytest.mark.parametrize(
    "password, expected",
    [
        ("Abcdef1!", True),
        ("Tr0ub4dor&3", True),
        ("password", False),
        ("PASSWORD123", False),
    ],
)
def test_is_strong_agrees_with_validation_results(password, expected):
    result = is_strong(password)
    assert isinstance(result, bool)
    assert result is (validate_password(password) == [])
    assert result is expected
