"""Tests for challenges/level02_strings/ex07_run_length_encoding.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex07_run_length_encoding.py -v
"""

import pytest

from challenges.level02_strings.ex07_run_length_encoding import encode, decode

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, expected",
    [
        ("", ""),
        ("a", "a1"),
        ("abc", "a1b1c1"),
        ("aaabcc", "a3b1c2"),
        ("WWWWWWWWWWWWBWW", "W12B1W2"),
        ("x" * 10, "x10"),
        ("a" * 12, "a12"),
        ("aabaa", "a2b1a2"),
        ("aA", "a1A1"),
        ("  ", " 2"),
    ],
)
def test_encode_emits_one_character_and_count_for_each_run(text, expected):
    assert encode(text) == expected


@pytest.mark.parametrize(
    "encoded, expected",
    [
        ("", ""),
        ("a1", "a"),
        ("a1b1c1", "abc"),
        ("a3b1c2", "aaabcc"),
        ("W12B1W2", "WWWWWWWWWWWWBWW"),
        ("x10", "x" * 10),
        ("a2b1a2", "aabaa"),
        ("x2 3y1", "xx   y"),
        (" 2", "  "),
    ],
)
def test_decode_parses_single_and_multidigit_run_counts(encoded, expected):
    assert decode(encoded) == expected


@pytest.mark.parametrize("text", ["aaabcc", "hello  world", "x" * 35, "aAa"])
def test_encode_and_decode_round_trip(text):
    assert decode(encode(text)) == text


@pytest.mark.parametrize(
    "text", ["a1", "abc3", "1a", "a1b2"]
)
def test_encode_rejects_digits_that_would_be_ambiguous_in_the_format(text):
    with pytest.raises(ValueError):
        encode(text)


@pytest.mark.parametrize("encoded", ["a", "a3b", "3a", "a0", "a03", "a-1"])
def test_decode_rejects_malformed_runs(encoded):
    with pytest.raises(ValueError):
        decode(encoded)
