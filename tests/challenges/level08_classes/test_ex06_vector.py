"""Tests for challenges/level08_classes/ex06_vector.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex06_vector.py -v
"""

import pytest

from challenges.level08_classes.ex06_vector import Vector2D

# Tests derived from the challenge rules and edge cases.

def test_components_are_stored_as_attributes():
    vector = Vector2D(3, 4)
    assert vector.x == 3
    assert vector.y == 4


def test_operations_do_not_mutate_either_operand():
    left = Vector2D(3, 4)
    right = Vector2D(1, 2)
    left + right
    left - right
    left * 2
    2 * left
    abs(left)
    left.dot(right)
    left.normalized()
    assert left == Vector2D(3, 4)
    assert right == Vector2D(1, 2)


def test_vector_addition_subtraction_and_zero_vector_identities():
    vector = Vector2D(3, 4)
    zero = Vector2D(0, 0)
    assert vector + zero == vector
    assert vector - zero == vector
    assert vector - vector == zero


def test_scalar_multiplication_works_on_both_sides():
    vector = Vector2D(3, 4)
    assert vector * 3 == Vector2D(9, 12)
    assert 3 * vector == vector * 3
    assert vector * 0 == Vector2D(0, 0)
    assert vector * -1 == Vector2D(-3, -4)


def test_magnitude_dot_product_and_normalization():
    assert abs(Vector2D(0, 0)) == 0.0
    assert abs(Vector2D(-3, -4)) == 5.0
    assert Vector2D(1, 2).dot(Vector2D(-2, 1)) == 0

    vector = Vector2D(3, 4)
    normalized = vector.normalized()
    assert abs(normalized) == pytest.approx(1.0)
    assert normalized.x == pytest.approx(0.6)
    assert normalized.y == pytest.approx(0.8)
    assert vector == Vector2D(3, 4)


def test_dot_rejects_non_vector():
    with pytest.raises(TypeError):
        Vector2D(1, 2).dot((1, 2))


def test_zero_vector_cannot_be_normalized():
    with pytest.raises(ValueError, match="cannot normalize the zero vector"):
        Vector2D(0, 0).normalized()


@pytest.mark.parametrize("scalar", [True, False])
def test_scalar_multiplication_rejects_bools(scalar):
    with pytest.raises(TypeError):
        Vector2D(1, 2) * scalar
    with pytest.raises(TypeError):
        scalar * Vector2D(1, 2)


@pytest.mark.parametrize(
    "method, operand",
    [
        ("__add__", 5),
        ("__sub__", 5),
        ("__mul__", "2"),
        ("__rmul__", "2"),
        ("__eq__", (1, 2)),
    ],
)
def test_operator_methods_return_notimplemented_for_unsupported_operands(method, operand):
    assert getattr(Vector2D(1, 2), method)(operand) is NotImplemented


def test_vector_equality_hashing_and_repr():
    assert Vector2D(1, 2) == Vector2D(1, 2)
    assert Vector2D(1, 2) != Vector2D(2, 1)
    assert Vector2D(1, 2) != (1, 2)
    assert hash(Vector2D(1, 2)) == hash(Vector2D(1, 2))
    assert len({Vector2D(1, 2), Vector2D(1, 2)}) == 1
    assert repr(Vector2D(3, 4)) == "Vector2D(3, 4)"
    assert repr(Vector2D(1.5, -2)) == "Vector2D(1.5, -2)"


@pytest.mark.parametrize(
    "operation",
    [
        lambda vector: vector + 5,
        lambda vector: vector * vector,
        lambda vector: vector * "2",
    ],
)
def test_unsupported_vector_operations_raise_type_error(operation):
    with pytest.raises(TypeError):
        operation(Vector2D(1, 2))


@pytest.mark.parametrize("x, y", [("1", 2), (True, 2), (1, False)])
def test_vector_components_must_be_numbers_and_not_bools(x, y):
    with pytest.raises(TypeError):
        Vector2D(x, y)
