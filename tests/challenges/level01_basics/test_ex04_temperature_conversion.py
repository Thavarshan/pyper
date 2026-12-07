"""Tests for challenges/level01_basics/ex04_temperature_conversion.py

Write your tests here first, run them and watch them fail, then implement
the solution until they pass. The "EDGE CASES TO TEST" section of the
challenge file lists good cases to cover.

Run just this file:
    pytest tests/challenges/level01_basics/test_ex04_temperature_conversion.py -v
"""

import pytest

from challenges.level01_basics.ex04_temperature_conversion import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
)


@pytest.mark.parametrize(
    "c, expected",
    [(0, 32.0), (100, 212.0), (-40, -40.0), (37, 98.6), (-273.15, -459.67)],
)
def test_celsius_to_fahrenheit(c, expected):
    result = celsius_to_fahrenheit(c)
    assert isinstance(result, float)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "f, expected",
    [(32, 0.0), (212, 100.0), (-40, -40.0), (98.6, 37.0), (-459.67, -273.15)],
)
def test_fahrenheit_to_celsius(f, expected):
    result = fahrenheit_to_celsius(f)
    assert isinstance(result, float)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize("c", [-273.150001, -273.16, -300])
def test_celsius_below_absolute_zero_raises(c):
    with pytest.raises(ValueError):
        celsius_to_fahrenheit(c)


@pytest.mark.parametrize("f", [-459.670001, -460, -500])
def test_fahrenheit_below_absolute_zero_raises(f):
    with pytest.raises(ValueError):
        fahrenheit_to_celsius(f)


@pytest.mark.parametrize("c", [-100, -40, 0, 20.123456, 25.5, 37, 100, 1000])
def test_round_trip(c):
    assert fahrenheit_to_celsius(celsius_to_fahrenheit(c)) == pytest.approx(c)


def test_conversion_keeps_precision():
    assert celsius_to_fahrenheit(1.234567) == pytest.approx(34.2222206)
    assert fahrenheit_to_celsius(1) == pytest.approx(-17.22222222222222)


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


def test_celsius_to_kelvin():
    from challenges.level01_basics import ex04_temperature_conversion as module

    if not hasattr(module, "celsius_to_kelvin"):
        pytest.skip("celsius_to_kelvin stretch goal not implemented")
    assert module.celsius_to_kelvin(0) == pytest.approx(273.15)
    assert module.celsius_to_kelvin(-273.15) == pytest.approx(0.0)
    assert module.celsius_to_kelvin(100) == pytest.approx(373.15)


def test_kelvin_to_celsius():
    from challenges.level01_basics import ex04_temperature_conversion as module

    if not hasattr(module, "kelvin_to_celsius"):
        pytest.skip("kelvin_to_celsius stretch goal not implemented")
    assert module.kelvin_to_celsius(273.15) == pytest.approx(0.0)
    assert module.kelvin_to_celsius(0) == pytest.approx(-273.15)
    assert module.kelvin_to_celsius(373.15) == pytest.approx(100.0)


def test_kelvin_round_trip():
    from challenges.level01_basics import ex04_temperature_conversion as module

    if not hasattr(module, "celsius_to_kelvin") or not hasattr(
        module, "kelvin_to_celsius"
    ):
        pytest.skip("kelvin stretch goals not implemented")
    assert module.kelvin_to_celsius(module.celsius_to_kelvin(25.5)) == pytest.approx(
        25.5
    )


@pytest.mark.parametrize(
    "value, from_unit, to_unit, expected",
    [
        (0, "C", "F", 32.0),
        (32, "F", "C", 0.0),
        (0, "C", "K", 273.15),
        (273.15, "K", "C", 0.0),
        (100, "C", "F", 212.0),
    ],
)
def test_convert_supported_units(value, from_unit, to_unit, expected):
    from challenges.level01_basics import ex04_temperature_conversion as module

    if not hasattr(module, "convert"):
        pytest.skip("convert stretch goal not implemented")
    assert module.convert(value, from_unit, to_unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    "value, from_unit, to_unit",
    [(0, "C", "X"), (0, "X", "C"), (0, "kelvin", "C")],
)
def test_convert_rejects_unknown_units(value, from_unit, to_unit):
    from challenges.level01_basics import ex04_temperature_conversion as module

    if not hasattr(module, "convert"):
        pytest.skip("convert stretch goal not implemented")
    with pytest.raises(ValueError):
        module.convert(value, from_unit, to_unit)
