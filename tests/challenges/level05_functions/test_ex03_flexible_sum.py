"""Tests for challenges/level05_functions/ex03_flexible_sum.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex03_flexible_sum.py -v
"""

import pytest

from challenges.level05_functions.ex03_flexible_sum import flexible_sum, describe_call

# Tests derived from the challenge rules and edge cases.

def test_flexible_sum_handles_empty_positional_and_keyword_arguments():
    assert flexible_sum() == 0
    assert flexible_sum(1, 2, 3) == 6
    assert flexible_sum(a=1, b=2) == 3
    assert flexible_sum(*[1, 2], **{"x": 3}) == 6


def test_flexible_sum_supports_negative_numbers_and_floats():
    assert flexible_sum(-1, 0.5) == pytest.approx(-0.5)


@pytest.mark.parametrize("args, kwargs", [((1, True), {}), ((None,), {}), (("1",), {}), (([1],), {})])
def test_flexible_sum_rejects_bools_and_non_numeric_values(args, kwargs):
    with pytest.raises(TypeError):
        flexible_sum(*args, **kwargs)


def test_describe_call_formats_positional_and_keyword_arguments():
    assert describe_call() == "args=(); kwargs={}"
    assert describe_call(42) == "args=(42); kwargs={}"
    assert describe_call(name="Bob") == "args=(); kwargs={name='Bob'}"
    assert describe_call(1, "x", flag=True) == "args=(1, 'x'); kwargs={flag=True}"


def test_flexible_sum_returns_int_when_all_values_are_ints():
    result = flexible_sum(1, 2, 3)
    assert result == 6
    assert isinstance(result, int)


def test_flexible_sum_returns_float_when_any_value_is_a_float():
    result = flexible_sum(1, 2.5, bonus=10)
    assert result == pytest.approx(13.5)
    assert isinstance(result, float)

    keyword_float = flexible_sum(a=1, b=2.0)
    assert keyword_float == pytest.approx(3.0)
    assert isinstance(keyword_float, float)


def test_flexible_sum_error_message_includes_bad_value_repr():
    with pytest.raises(TypeError, match="not a number") as excinfo:
        flexible_sum(1, "2")
    assert "'2'" in str(excinfo.value)

    with pytest.raises(TypeError, match="not a number") as excinfo:
        flexible_sum(hello="x")
    assert "'x'" in str(excinfo.value)


@pytest.mark.parametrize(
    "kwargs",
    [{"flag": True}, {"value": None}, {"value": "1"}, {"value": [1]}],
)
def test_flexible_sum_rejects_bad_keyword_values(kwargs):
    with pytest.raises(TypeError):
        flexible_sum(**kwargs)


def test_describe_call_handles_multiple_positional_arguments_without_trailing_comma():
    assert describe_call(1, "a", None) == "args=(1, 'a', None); kwargs={}"
    assert describe_call(42) == "args=(42); kwargs={}"


def test_describe_call_preserves_keyword_argument_order():
    assert describe_call(x=1, y="hi") == "args=(); kwargs={x=1, y='hi'}"
    assert describe_call(1, 2, b=3, a=4) == "args=(1, 2); kwargs={b=3, a=4}"


def test_flexible_sum_accepts_decimal_and_fraction_stretch_goal():
    from decimal import Decimal
    from fractions import Fraction

    assert flexible_sum(Decimal("1.5"), Decimal("2.5")) == Decimal("4")
    assert flexible_sum(Fraction(1, 2), Fraction(1, 3)) == Fraction(5, 6)
    with pytest.raises(TypeError):
        flexible_sum(Decimal("1"), True)


def test_call_with_stretch_goal_forwards_arguments():
    from challenges.level05_functions.ex03_flexible_sum import call_with

    def add(a, b=0):
        return a + b

    assert call_with(add, 1, 2) == 3
    assert call_with(add, 1, b=2) == 3
