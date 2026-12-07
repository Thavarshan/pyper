"""Tests for challenges/level08_classes/ex02_rectangle.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex02_rectangle.py -v
"""

import pytest

from challenges.level08_classes.ex02_rectangle import Rectangle

# Tests derived from the challenge rules and edge cases.

def test_area_perimeter_and_square_status():
    rectangle = Rectangle(2.5, 1.5)
    assert rectangle.area() == pytest.approx(3.75)
    assert rectangle.perimeter() == pytest.approx(8.0)
    assert rectangle.is_square() is False
    rectangle.width = 1.5
    assert rectangle.is_square() is True


def test_area_and_perimeter_with_integers():
    rectangle = Rectangle(3, 4)
    assert rectangle.area() == 12
    assert rectangle.perimeter() == 14


@pytest.mark.parametrize("width, height", [(0, 5), (5, -1), (5, 0), (-1, 5)])
def test_dimensions_must_be_positive(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)


@pytest.mark.parametrize(
    "width, height", [("3", 4), (True, 4), (4, "3"), (4, True), (4, False)]
)
def test_dimensions_must_be_real_numbers_not_bools(width, height):
    with pytest.raises(TypeError):
        Rectangle(width, height)


@pytest.mark.parametrize(
    "attribute, value",
    [("width", 0), ("height", -1), ("width", "4"), ("height", True), ("width", False)],
)
def test_invalid_dimension_assignment_raises_and_preserves_old_value(attribute, value):
    rectangle = Rectangle(3, 4)
    original = getattr(rectangle, attribute)
    with pytest.raises((ValueError, TypeError)):
        setattr(rectangle, attribute, value)
    assert getattr(rectangle, attribute) == original


def test_square_factory_and_equality():
    square = Rectangle.square(3)
    assert square == Rectangle(3, 3)
    assert square.is_square() is True
    with pytest.raises(ValueError):
        Rectangle.square(0)
    assert Rectangle(2, 3) != Rectangle(3, 2)
    assert Rectangle(2, 3) != (2, 3)


@pytest.mark.parametrize("size", [0, -1])
def test_square_factory_rejects_nonpositive_size(size):
    with pytest.raises(ValueError):
        Rectangle.square(size)


@pytest.mark.parametrize("size", ["3", True])
def test_square_factory_rejects_wrong_types(size):
    with pytest.raises(TypeError):
        Rectangle.square(size)


def test_equality_with_non_rectangle_returns_notimplemented():
    rectangle = Rectangle(2, 3)
    assert rectangle.__eq__((2, 3)) is NotImplemented
    assert (rectangle == (2, 3)) is False
    assert Rectangle(2, 3) == Rectangle(2, 3)


def test_rectangles_are_unhashable_because_they_are_mutable():
    assert Rectangle.__hash__ is None
    with pytest.raises(TypeError):
        {Rectangle(1, 1)}


def test_repr_uses_dimension_values():
    assert repr(Rectangle(2, 3)) == "Rectangle(width=2, height=3)"
    assert repr(Rectangle(2.5, 1)) == "Rectangle(width=2.5, height=1)"
