"""Tests for challenges/level08_classes/ex01_bank_account.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex01_bank_account.py -v
"""

import pytest

from challenges.level08_classes.ex01_bank_account import BankAccount, InsufficientFundsError

# Tests derived from the challenge rules and edge cases.

def test_owner_is_stored_as_a_plain_attribute():
    account = BankAccount("Alice", 10)
    assert account.owner == "Alice"


@pytest.mark.parametrize("owner", ["   ", "\t\n", 123])
def test_owner_must_be_a_non_blank_string(owner):
    with pytest.raises(ValueError):
        BankAccount(owner, 10)


@pytest.mark.parametrize("balance", ["10", False])
def test_initial_balance_must_be_a_number_and_not_a_bool(balance):
    with pytest.raises(TypeError):
        BankAccount("Bob", balance)


def test_new_account_defaults_and_successful_transactions():
    account = BankAccount("Bob")
    assert account.balance == 0
    assert account.transactions == []
    assert account.deposit(25) == 25
    assert account.withdraw(5) == 20
    assert account.transactions == [("deposit", 25), ("withdraw", 5)]


def test_starting_balance_is_not_recorded_as_a_transaction():
    account = BankAccount("Alice", 100)
    assert account.transactions == []


def test_withdrawing_exact_balance_is_allowed():
    account = BankAccount("Alice", 10)
    assert account.withdraw(10) == 0
    assert account.balance == 0


def test_withdrawal_over_balance_changes_neither_balance_nor_history():
    account = BankAccount("Alice", 10)
    account.deposit(2)
    balance, history = account.balance, account.transactions
    with pytest.raises(InsufficientFundsError):
        account.withdraw(20)
    assert account.balance == balance
    assert account.transactions == history


@pytest.mark.parametrize(
    "method, amount, error",
    [
        ("deposit", 0, ValueError),
        ("deposit", -5, ValueError),
        ("withdraw", 0, ValueError),
        ("withdraw", -1, ValueError),
        ("deposit", "10", TypeError),
        ("withdraw", "10", TypeError),
        ("deposit", False, TypeError),
        ("withdraw", True, TypeError),
    ],
)
def test_transaction_amounts_are_validated(method, amount, error):
    account = BankAccount("Alice", 10)
    with pytest.raises(error):
        getattr(account, method)(amount)
    assert account.balance == 10
    assert account.transactions == []


def test_failed_operations_are_not_recorded_in_history():
    account = BankAccount("Alice", 10)
    with pytest.raises(ValueError):
        account.deposit(0)
    with pytest.raises(InsufficientFundsError):
        account.withdraw(20)
    assert account.transactions == []


def test_insufficient_funds_error_is_a_value_error():
    assert issubclass(InsufficientFundsError, ValueError)
    account = BankAccount("Alice", 10)
    with pytest.raises(ValueError):
        account.withdraw(20)


def test_initial_owner_and_balance_are_validated():
    with pytest.raises(ValueError):
        BankAccount("", 10)
    with pytest.raises(ValueError):
        BankAccount(None, 10)
    with pytest.raises(ValueError):
        BankAccount("Bob", -1)
    with pytest.raises(TypeError):
        BankAccount("Bob", True)


def test_balance_is_read_only_and_transaction_history_is_a_copy():
    account = BankAccount("Alice", 10)
    with pytest.raises(AttributeError):
        account.balance = 999
    history = account.transactions
    history.append(("deposit", 100))
    assert account.transactions == []


def test_transactions_is_read_only():
    account = BankAccount("Alice", 10)
    with pytest.raises(AttributeError):
        account.transactions = []


def test_repr_formats_owner_and_balance_to_two_decimal_places():
    assert repr(BankAccount("Alice", 150)) == "BankAccount(owner='Alice', balance=150.00)"
    assert repr(BankAccount("Al", 10.5)) == "BankAccount(owner='Al', balance=10.50)"


def test_accounts_keep_independent_balances_and_histories():
    first, second = BankAccount("A"), BankAccount("B")
    first.deposit(5)
    assert first.balance == 5
    assert second.balance == 0
    assert second.transactions == []
