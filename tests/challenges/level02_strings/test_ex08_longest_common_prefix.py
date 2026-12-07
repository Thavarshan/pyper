"""Tests for challenges/level02_strings/ex08_longest_common_prefix.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level02_strings/test_ex08_longest_common_prefix.py -v
"""

import pytest

from challenges.level02_strings.ex08_longest_common_prefix import longest_common_prefix

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "strings, expected",
    [
        ([], ""),
        (["interview"], "interview"),
        (["dog", "racecar", "car"], ""),
        (["ab", "abc", "abcd"], "ab"),
        (["same", "same"], "same"),
        (["abc", "", "abd"], ""),
        (["Ab", "ab"], ""),
        (["ab", "a"], "a"),
        (["abcd", "abc", "ab"], "ab"),
        (["flower", "flow", "flight"], "fl"),
    ],
)
def test_finds_exact_case_sensitive_prefix_shared_by_all_strings(strings, expected):
    assert longest_common_prefix(strings) == expected


def test_longest_common_prefix_does_not_modify_the_input_list():
    strings = ["abcd", "abc", "ab"]
    original = strings.copy()
    longest_common_prefix(strings)
    assert strings == original
