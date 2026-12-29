import pytest

from bank_account import BankAccount, InsufficientFundsError


@pytest.fixture
def account():
    acc = BankAccount("Group 6", 1000)   # setup
    yield acc
    acc.close()                          # teardown


# ---------- Task 6.1: normal cases ----------
def test_new_account_starts_at_zero():
    assert BankAccount("Ada").balance == 0


def test_deposit_increases_balance(account):
    account.deposit(500)
    assert account.balance == 1500


def test_withdraw_reduces_balance(account):
    account.withdraw(400)
    assert account.balance == 600


# ---------- Task 6.1: boundary cases ----------
def test_deposit_smallest_amount(account):
    account.deposit(1)
    assert account.balance == 1001


def test_withdraw_exact_balance(account):
    account.withdraw(1000)
    assert account.balance == 0


def test_withdraw_one_more_than_balance(account):
    with pytest.raises(InsufficientFundsError):
        account.withdraw(1001)
    assert account.balance == 1000


# ---------- Task 6.1: exception cases ----------
def test_negative_opening_balance():
    with pytest.raises(ValueError, match="cannot be negative"):
        BankAccount("Ada", -1)


def test_balance_is_read_only(account):
    with pytest.raises(AttributeError):
        account.balance = 5000


def test_closed_account_rejects_deposit(account):
    account.close()
    with pytest.raises(ValueError, match="closed"):
        account.deposit(100)
