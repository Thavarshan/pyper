"""Tests for challenges/level07_recursion/ex07_generate_parentheses.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex07_generate_parentheses.py -v
"""

import pytest

from challenges.level07_recursion.ex07_generate_parentheses import generate_parentheses

# Tests derived from the challenge rules and edge cases.

def _is_balanced(text):
    depth = 0
    for char in text:
        depth += 1 if char == "(" else -1
        if depth < 0:
            return False
    return depth == 0


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, [""]),
        (1, ["()"]),
        (2, ["(())", "()()"]),
        (
            3,
            ["((()))", "(()())", "(())()", "()(())", "()()()"],
        ),
    ],
)
def test_generates_parentheses_in_expected_order(n, expected):
    assert generate_parentheses(n) == expected


@pytest.mark.parametrize("n, expected_count", [(4, 14), (5, 42), (6, 132)])
def test_parentheses_count_and_validity(n, expected_count):
    results = generate_parentheses(n)
    assert len(results) == expected_count
    assert len(set(results)) == len(results)
    assert results == sorted(results)
    assert all(len(item) == 2 * n for item in results)
    assert all(_is_balanced(item) for item in results)


def test_invalid_n_is_rejected():
    with pytest.raises(ValueError):
        generate_parentheses(-1)
    with pytest.raises(TypeError):
        generate_parentheses("3")
