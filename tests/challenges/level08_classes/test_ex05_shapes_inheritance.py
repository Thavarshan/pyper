"""Tests for challenges/level08_classes/ex05_shapes_inheritance.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex05_shapes_inheritance.py -v
"""

import math

import pytest

from challenges.level08_classes.ex05_shapes_inheritance import Circle, Shape, Square, Triangle, total_area

# Tests derived from the challenge rules and edge cases.


def test_shape_is_abstract_and_requires_area_implementation():
    class MissingArea(Shape):
        def perimeter(self):
            return 0

    with pytest.raises(TypeError):
        Shape()
    with pytest.raises(TypeError):
        MissingArea()


def test_circle_and_square_dimensions_and_measurements():
    circle = Circle(1)
    assert isinstance(circle, Shape)
    assert circle.area() == pytest.approx(math.pi)
    assert circle.perimeter() == pytest.approx(2 * math.pi)
    square = Square(2)
    assert square.area() == 4
    assert square.perimeter() == 8


@pytest.mark.parametrize("factory, value", [(Circle, -1), (Square, 0)])
def test_circle_and_square_reject_nonpositive_sizes(factory, value):
    with pytest.raises(ValueError):
        factory(value)


def test_shape_dimensions_reject_wrong_types():
    with pytest.raises(TypeError):
        Square("2")


@pytest.mark.parametrize(
    "factory, args",
    [
        (Circle, ("1",)),
        (Circle, (True,)),
        (Square, ("2",)),
        (Square, (False,)),
        (Triangle, ("3", 4, 5)),
        (Triangle, (3, True, 5)),
        (Triangle, (3, 4, False)),
    ],
)
def test_all_shape_dimensions_reject_wrong_types(factory, args):
    with pytest.raises(TypeError):
        factory(*args)


@pytest.mark.parametrize(
    "sides",
    [(0, 4, 5), (3, 0, 5), (3, 4, 0), (-1, 4, 5), (3, -4, 5), (3, 4, -5)],
)
def test_triangle_rejects_nonpositive_sides(sides):
    with pytest.raises(ValueError):
        Triangle(*sides)


def test_shapes_store_dimensions_as_public_attributes():
    circle = Circle(2)
    square = Square(3)
    triangle = Triangle(3, 4, 5)
    assert circle.radius == 2
    assert square.side == 3
    assert (triangle.a, triangle.b, triangle.c) == (3, 4, 5)


def test_all_concrete_shapes_are_shape_instances():
    assert isinstance(Circle(1), Shape)
    assert isinstance(Square(1), Shape)
    assert isinstance(Triangle(3, 4, 5), Shape)


def test_triangle_uses_valid_sides_and_rejects_degenerate_shapes():
    triangle = Triangle(3, 4, 5)
    assert triangle.area() == pytest.approx(6)
    assert triangle.perimeter() == 12
    for sides in [(1, 2, 3), (1, 1, 5)]:
        with pytest.raises(ValueError):
            Triangle(*sides)


def test_describe_names_concrete_shape_and_formats_measurements():
    assert Circle(1).describe() == "Circle with area 3.14 and perimeter 6.28"
    assert Square(2).describe() == "Square with area 4.00 and perimeter 8.00"
    assert Triangle(3, 4, 5).describe() == "Triangle with area 6.00 and perimeter 12.00"


def test_total_area_handles_empty_and_mixed_shape_iterables():
    shapes = [Circle(1), Square(2), Triangle(3, 4, 5)]
    assert total_area([]) == 0
    assert total_area(shapes) == pytest.approx(math.pi + 4 + 6)


def test_total_area_accepts_any_iterable():
    shapes = (shape for shape in [Square(2), Triangle(3, 4, 5)])
    assert total_area(shapes) == pytest.approx(10)
