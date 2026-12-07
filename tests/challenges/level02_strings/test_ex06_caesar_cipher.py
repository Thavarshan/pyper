"""Tests for challenges/level02_strings/ex06_caesar_cipher.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex06_caesar_cipher.py -v
"""

import pytest

from challenges.level02_strings.ex06_caesar_cipher import encrypt, decrypt

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "text, shift, expected",
    [
        ("", 5, ""),
        ("abc", 1, "bcd"),
        ("Hello, World!", 3, "Khoor, Zruog!"),
        ("xyz", 3, "abc"),
        ("z", 1, "a"),
        ("Z", 1, "A"),
        ("a", -1, "z"),
        ("Hi!", 0, "Hi!"),
        ("Hi!", 26, "Hi!"),
        ("abc", 27, "bcd"),
        ("abc", 52, "abc"),
        ("abc", 1000, "mno"),
        ("AbC", 1, "BcD"),
        ("a1 b!", 5, "f1 g!"),
        ("café 🙂", 1, "dbgé 🙂"),
    ],
)
def test_encrypt_handles_wraparound_shifts_case_and_nonletters(text, shift, expected):
    assert encrypt(text, shift) == expected


@pytest.mark.parametrize("shift", [-30, 0, 3, 26, 1000])
def test_decrypt_reverses_encryption_for_positive_and_negative_shifts(shift):
    text = "Az by! 19"
    assert decrypt(encrypt(text, shift), shift) == text


def test_decrypt_applies_inverse_shift():
    assert decrypt("bcd", 1) == "abc"


def test_decrypt_undoes_the_documented_example():
    assert decrypt("Khoor, Zruog!", 3) == "Hello, World!"


@pytest.mark.parametrize("shift", [1, 3, 26, 1000])
def test_encrypt_with_negative_shift_matches_decrypt(shift):
    text = "Hello, World! 123"
    assert encrypt(text, -shift) == decrypt(text, shift)


@pytest.mark.parametrize("text", ["", "a", "Hello, World!", "café 🙂 123"])
def test_encrypt_returns_a_string_of_the_same_length(text):
    result = encrypt(text, 7)
    assert isinstance(result, str)
    assert len(result) == len(text)
