"""Tests for challenges/level05_functions/ex06_fibonacci_generator.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex06_fibonacci_generator.py -v
"""

import inspect

import pytest

from challenges.level05_functions.ex06_fibonacci_generator import fibonacci, take, fibonacci_up_to

# Tests derived from the challenge rules and edge cases.


def test_fibonacci_is_a_generator_function_with_expected_prefix():
    assert inspect.isgeneratorfunction(fibonacci)
    generator = fibonacci()
    assert [next(generator) for _ in range(4)] == [0, 1, 1, 2]


def test_fibonacci_generators_are_independent_and_support_large_integers():
    first, second = fibonacci(), fibonacci()
    assert next(first) == 0
    assert next(first) == 1
    assert next(second) == 0
    assert take(51, fibonacci())[-1] == 12586269025


@pytest.mark.parametrize(
    "n, iterable, expected",
    [(0, [1, 2], []), (5, [1, 2], [1, 2]), (3, [], [])],
)
def test_take_returns_up_to_requested_number_of_items(n, iterable, expected):
    assert take(n, iterable) == expected


def test_take_rejects_negative_count_and_does_not_overconsume():
    with pytest.raises(ValueError):
        take(-1, [1, 2])
    generator = iter([1, 2, 3, 4])
    assert take(2, generator) == [1, 2]
    assert next(generator) == 3


@pytest.mark.parametrize(
    "limit, expected",
    [(0, [0]), (1, [0, 1, 1]), (2, [0, 1, 1, 2]), (3, [0, 1, 1, 2, 3]), (-5, [])],
)
def test_fibonacci_up_to_includes_terms_not_greater_than_limit(limit, expected):
    assert list(fibonacci_up_to(limit)) == expected


def test_fibonacci_up_to_is_a_generator_function_and_documented_example():
    assert inspect.isgeneratorfunction(fibonacci_up_to)
    assert list(fibonacci_up_to(20)) == [0, 1, 1, 2, 3, 5, 8, 13]


def test_take_documented_infinite_and_string_examples():
    assert take(10, fibonacci()) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert take(3, "hello") == ["h", "e", "l"]


def test_take_returns_a_list():
    result = take(3, (10, 20, 30))
    assert result == [10, 20, 30]
    assert isinstance(result, list)


def test_take_does_not_use_itertools_islice(monkeypatch):
    import itertools

    def forbidden(*args, **kwargs):
        raise AssertionError("itertools.islice must not be used")

    with monkeypatch.context() as patch:
        patch.setattr(itertools, "islice", forbidden)
        assert take(3, [1, 2, 3, 4]) == [1, 2, 3]


def test_evens_stretch_goal_is_lazy():
    from challenges.level05_functions.ex06_fibonacci_generator import evens

    result = evens([1, 2, 3, 4])
    assert not isinstance(result, list)
    assert list(result) == [2, 4]


def test_chunked_stretch_goal_yields_lists_of_size():
    from challenges.level05_functions.ex06_fibonacci_generator import chunked

    assert list(chunked([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(chunked([], 3)) == []
    assert list(chunked([1, 2], 2)) == [[1, 2]]
