"""Tests for challenges/level05_functions/ex04_compose.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex04_compose.py -v
"""

import pytest

from challenges.level05_functions.ex04_compose import compose, pipe

# Tests derived from the challenge rules and edge cases.

def test_empty_composition_and_pipe_are_identity_operations():
    assert compose()(5) == 5
    assert pipe(7) == 7


def test_compose_applies_functions_right_to_left_and_pipe_left_to_right():
    def add_one(value):
        return value + 1

    def double(value):
        return value * 2

    assert compose(add_one, double)(5) == 11
    assert compose(double, add_one)(5) == 12
    assert pipe(5, double, add_one) == 11
    assert compose(add_one, double)(5) == pipe(5, double, add_one)


def test_composition_can_change_value_types():
    assert compose(len, str.strip)("  hi ") == 2
    assert pipe("  hi ", str.strip, len) == 2


def test_composing_is_lazy_and_composed_callable_can_be_reused():
    calls = []

    def record(value):
        calls.append(value)
        return value * 2

    composed = compose(record)
    assert calls == []
    assert composed(1) == 2
    assert composed(2) == 4
    assert calls == [1, 2]


def test_single_function_compose_and_pipe():
    assert compose(abs)(-3) == 3
    assert pipe(-3, abs) == 3


def test_documented_pipe_examples():
    add_one = lambda x: x + 1
    double = lambda x: x * 2

    assert pipe(5, add_one, double) == 12
    assert pipe("  Hi ", str.strip, str.lower, len) == 2


def test_three_function_compose_matches_reversed_pipe():
    def add_one(value):
        return value + 1

    def double(value):
        return value * 2

    def negate(value):
        return -value

    assert compose(add_one, double, negate)(5) == pipe(5, negate, double, add_one)
    assert compose(add_one, double, negate)(5) == -9


def test_compose_does_not_call_any_function_until_invoked():
    calls = []

    def make(name):
        def step(value):
            calls.append(name)
            return value + 1

        return step

    composed = compose(make("a"), make("b"), make("c"))
    assert calls == []
    assert composed(0) == 3
    assert calls == ["c", "b", "a"]


def test_compose_returns_a_callable():
    assert callable(compose())
    assert callable(compose(abs))


def test_composed_function_is_reusable_with_independent_calls():
    composed = compose(lambda x: x + 1, lambda x: x * 2)
    assert composed(1) == 3
    assert composed(2) == 5
    assert composed(1) == 3


def test_compose_and_pipe_propagate_exceptions():
    def boom(value):
        raise KeyError("boom")

    with pytest.raises(KeyError, match="boom"):
        compose(str, boom)(1)
    with pytest.raises(KeyError, match="boom"):
        pipe(1, boom)


def test_compose_rightmost_takes_multiple_arguments_stretch_goal():
    assert compose(str, max)(3, 9, 4) == "9"


def test_compose_rejects_non_callable_at_compose_time_stretch_goal():
    with pytest.raises(TypeError):
        compose(abs, "not callable")
