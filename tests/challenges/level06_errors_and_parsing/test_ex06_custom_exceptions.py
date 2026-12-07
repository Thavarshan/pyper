"""Tests for challenges/level06_errors_and_parsing/ex06_custom_exceptions.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex06_custom_exceptions.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex06_custom_exceptions import (
    ValidationError,
    AgeError,
    EmailError,
    validate_user,
)

# Tests derived from the challenge rules and edge cases.

def test_validation_error_hierarchy_and_exception_attributes():
    assert issubclass(ValidationError, Exception)
    assert issubclass(AgeError, ValidationError)
    assert issubclass(EmailError, ValidationError)
    assert not issubclass(AgeError, EmailError)

    error = ValidationError("name", "name must not be blank")
    assert error.field == "name"
    assert error.message == "name must not be blank"
    assert str(error) == "name must not be blank"


def test_subclasses_inherit_the_attribute_storing_init():
    age_error = AgeError("age", "bad age")
    assert age_error.field == "age"
    assert age_error.message == "bad age"
    assert str(age_error) == "bad age"

    email_error = EmailError("email", "bad email")
    assert email_error.field == "email"
    assert email_error.message == "bad email"
    assert str(email_error) == "bad email"


def test_valid_user_values_are_cleaned():
    assert validate_user("  Ada ", 36, "Ada@Example.com") == {
        "name": "Ada",
        "age": 36,
        "email": "ada@example.com",
    }


@pytest.mark.parametrize("name", ["", "   ", None, 123])
def test_invalid_name_is_reported_first(name):
    with pytest.raises(ValidationError) as excinfo:
        validate_user(name, -1, "bad")
    assert excinfo.value.field == "name"
    assert isinstance(excinfo.value.message, str)
    assert excinfo.value.message


@pytest.mark.parametrize("age", [-1, 151, True, False, 30.0, "30"])
def test_invalid_age_raises_age_error_with_field(age):
    with pytest.raises(AgeError) as excinfo:
        validate_user("Ada", age, "ada@example.com")
    assert excinfo.value.field == "age"
    assert isinstance(excinfo.value.message, str)
    assert excinfo.value.message


@pytest.mark.parametrize("age", [0, 150])
def test_age_boundaries_are_valid(age):
    assert validate_user("Ada", age, "a@b.c")["age"] == age


@pytest.mark.parametrize(
    "email",
    ["", "no-at-sign", "a@@b.com", "a@b@c.com", "@b.com", "a@bcom", "a@.com", "a@com.", "a b@c.com", None],
)
def test_invalid_email_raises_email_error_with_field(email):
    with pytest.raises(EmailError) as excinfo:
        validate_user("Ada", 30, email)
    assert excinfo.value.field == "email"
    assert isinstance(excinfo.value.message, str)
    assert excinfo.value.message


def test_email_subclass_is_caught_as_validation_error():
    with pytest.raises(ValidationError) as excinfo:
        validate_user("Ada", 30, "invalid")
    assert isinstance(excinfo.value, EmailError)


def test_age_error_is_reported_before_email_error():
    with pytest.raises(AgeError) as excinfo:
        validate_user("Ada", -1, "bad")
    assert excinfo.value.field == "age"
