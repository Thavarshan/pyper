"""Tests for challenges/level10_data_structures/ex01_valid_parentheses.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex01_valid_parentheses.py -v
"""

import pytest

from challenges.level10_data_structures.ex01_valid_parentheses import is_valid

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        # Documented examples and rule 2: the empty string is balanced.
        ("", True),
        ("()", True),
        ("()[]{}", True),
        ("{[()]}", True),
        # Deep nesting and mixed, correctly ordered nesting.
        ("((()))", True),
        ("(((())))", True),
        ("[({})]", True),
        ("[]{}()", True),
        ("[()]{}", True),
        # Openers that are never closed.
        ("(", False),
        ("(()", False),
        ("(((", False),
        ("((())", False),
        ("(){", False),
        ("{[", False),
        # Closing brackets with an empty stack or bad order.
        (")", False),
        (")))", False),
        ("}{", False),
        ("][", False),
        ("(}", False),
        # Right kinds, wrong nesting order.
        ("([)]", False),
        ("[(])", False),
        ("{[}]", False),
        ("{[(])}", False),
        # Odd-length strings can never be balanced.
        ("())", False),
        ("[", False),
        ("]", False),
    ],
)
def test_validates_balanced_bracket_order(text, expected):
    assert is_valid(text) is expected


def test_stretch_first_error_index_when_available():
    try:
        from challenges.level10_data_structures.ex01_valid_parentheses import (
            first_error_index,
        )
    except ImportError:
        pytest.skip("optional stretch goal first_error_index is not implemented")

    # -1 means balanced.
    assert first_error_index("") == -1
    assert first_error_index("()[]{}") == -1
    assert first_error_index("{[()]}") == -1

    # A closing bracket that breaks balance points at that character.
    assert first_error_index(")") == 0
    assert first_error_index("([)]") == 2
    assert first_error_index("(]") == 1
    assert first_error_index("())") == 2

    # Openers left over at the end report len(s).
    assert first_error_index("(") == 1
    assert first_error_index("(){") == 3
    assert first_error_index("([") == 2


def test_stretch_ignores_non_bracket_characters_when_supported():
    # Optional stretch goal. The base rules say tests will not rely on how
    # non-bracket characters are treated, so skip rather than fail.
    if is_valid("a(b[c]d)e") is not True:
        pytest.skip("optional stretch goal: non-bracket characters are ignored")

    assert is_valid("a(b[c]d)e") is True
    assert is_valid("a(b[c]de") is False
