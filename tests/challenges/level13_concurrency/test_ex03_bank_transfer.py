"""Tests for challenges/level13_concurrency/ex03_bank_transfer.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex03_bank_transfer.py -v
"""

import sys
import threading

import pytest

from challenges.level13_concurrency.ex03_bank_transfer import Account, total_balance, transfer

# Tests derived from the challenge rules and edge cases.


def test_transfer_moves_entire_balance_and_supports_reverse_account_order():
    first, second = Account(1, 10), Account(2, 0)
    transfer(first, second, 10)
    assert (first.balance, second.balance) == (0, 10)
    assert not first.lock.locked()
    assert not second.lock.locked()
    transfer(second, first, 4)
    assert (first.balance, second.balance) == (4, 6)


@pytest.mark.parametrize("amount", [0, -1])
def test_nonpositive_transfer_amount_is_rejected_without_changes(amount):
    source, target = Account(1, 10), Account(2, 5)
    with pytest.raises(ValueError):
        transfer(source, target, amount)
    assert (source.balance, target.balance) == (10, 5)
    assert not source.lock.locked()
    assert not target.lock.locked()


@pytest.mark.timeout(10)
def test_same_account_and_insufficient_funds_raise_without_changes():
    account, other = Account(1, 10), Account(2, 5)
    with pytest.raises(ValueError):
        transfer(account, account, 1)
    with pytest.raises(ValueError, match="insufficient funds"):
        transfer(account, other, 11)
    assert (account.balance, other.balance) == (10, 5)
    assert not account.lock.locked()
    assert not other.lock.locked()


def test_total_balance_does_not_reorder_the_callers_list():
    low, high = Account(1, 40), Account(2, 60)
    accounts = [high, low]
    original = list(accounts)

    assert total_balance(accounts) == 100
    assert accounts == original
    assert accounts[0] is high
    assert accounts[1] is low


def test_transfer_success_returns_none():
    source, target = Account(2, 10), Account(1, 0)
    assert transfer(source, target, 4) is None
    assert (source.balance, target.balance) == (6, 4)


def test_total_balance_handles_empty_input_and_releases_locks_on_error():
    assert total_balance([]) == 0
    accounts = [Account(1, 10), Account(2, 20)]
    assert total_balance(accounts) == 30
    assert all(not account.lock.locked() for account in accounts)

    normal = Account(1, 2)
    broken = Account(3, 1)
    broken.balance = "oops"
    with pytest.raises(TypeError):
        total_balance([normal, broken])
    assert not normal.lock.locked()
    assert not broken.lock.locked()


@pytest.mark.timeout(10)
def test_opposite_direction_transfers_do_not_deadlock_or_lose_money():
    first, second = Account(1, 1_000), Account(2, 1_000)
    barrier = threading.Barrier(2, timeout=5)
    errors = []

    def move(source, target):
        try:
            barrier.wait()
            for _ in range(1_000):
                transfer(source, target, 1)
        except BaseException as exc:
            errors.append(exc)

    threads = [
        threading.Thread(target=move, args=(first, second), daemon=True),
        threading.Thread(target=move, args=(second, first), daemon=True),
    ]
    old_interval = sys.getswitchinterval()
    try:
        sys.setswitchinterval(1e-6)
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=5)
        assert all(not thread.is_alive() for thread in threads)
    finally:
        sys.setswitchinterval(old_interval)
    assert errors == []
    assert total_balance([first, second]) == 2_000


@pytest.mark.timeout(10)
def test_concurrent_transfers_never_overdraw_source():
    source, target = Account(1, 50), Account(2, 0)
    barrier = threading.Barrier(10, timeout=5)
    outcomes = []
    outcomes_lock = threading.Lock()

    def attempt():
        barrier.wait()
        try:
            transfer(source, target, 10)
            result = "success"
        except ValueError as exc:
            assert "insufficient funds" in str(exc)
            result = "insufficient"
        with outcomes_lock:
            outcomes.append(result)

    threads = [threading.Thread(target=attempt, daemon=True) for _ in range(10)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=5)
    assert all(not thread.is_alive() for thread in threads)
    assert outcomes.count("success") == 5
    assert outcomes.count("insufficient") == 5
    assert source.balance == 0
    assert target.balance == 50
