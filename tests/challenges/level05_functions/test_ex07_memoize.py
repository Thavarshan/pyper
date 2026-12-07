"""Tests for challenges/level05_functions/ex07_memoize.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex07_memoize.py -v
"""

import pytest

from challenges.level05_functions.ex07_memoize import memoize

# Tests derived from the challenge rules and edge cases.

def test_memoized_function_returns_the_same_correct_result():
    @memoize
    def square(value):
        return value * value

    assert square(3) == 9
    assert square(3) == 9


def test_original_function_runs_once_per_distinct_argument_tuple():
    calls = []

    @memoize
    def add(a, b=0):
        calls.append((a, b))
        return a + b

    assert add(2, 3) == add(2, 3) == 5
    assert add(2, 4) == 6
    assert calls == [(2, 3), (2, 4)]
    assert len(add.cache) == 2


def test_zero_argument_call_uses_empty_tuple_cache_key():
    calls = []

    @memoize
    def answer():
        calls.append(None)
        return 42

    assert answer() == answer() == 42
    assert calls == [None]
    assert () in answer.cache


def test_memoized_functions_have_separate_caches_and_preserve_metadata():
    @memoize
    def first(value):
        """first docstring"""
        return value

    @memoize
    def second(value):
        return value * 2

    first(1)
    second(1)
    assert first.cache is not second.cache
    assert first.__name__ == "first"
    assert first.__doc__ == "first docstring"


def test_exceptions_propagate_and_failed_calls_are_not_cached():
    @memoize
    def fail(value):
        raise LookupError(value)

    with pytest.raises(LookupError, match="bad"):
        fail("bad")
    assert fail.cache == {}


def test_cache_maps_argument_tuples_to_results():
    @memoize
    def square(value):
        return value * value

    square(4)
    assert square.cache == {(4,): 16}
    square(3)
    assert square.cache == {(4,): 16, (3,): 9}


def test_recursive_calls_go_through_the_cache():
    calls = []

    @memoize
    def fib(n):
        calls.append(n)
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    assert fib(10) == 55
    assert len(calls) == 11


def test_memoize_supports_keyword_arguments_stretch_goal():
    calls = []

    @memoize
    def add(a, b=0):
        calls.append((a, b))
        return a + b

    assert add(1, b=2) == 3
    assert add(1, b=2) == 3
    assert calls == [(1, 2)]


def test_cache_clear_stretch_goal():
    @memoize
    def square(value):
        return value * value

    assert square(2) == 4
    assert square.cache == {(2,): 4}
    square.cache_clear()
    assert square.cache == {}
