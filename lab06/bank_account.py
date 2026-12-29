class InsufficientFundsError(Exception):
    """Raised when a withdrawal is larger than the balance."""


class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self.owner = owner
        self._balance = balance
        self.is_open = True

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._check(amount)
        self._balance += amount

    def withdraw(self, amount):
        self._check(amount)
        if amount > self._balance:
            raise InsufficientFundsError("Insufficient funds")
        self._balance -= amount

    def close(self):
        self.is_open = False

    def _check(self, amount):
        if not self.is_open:
            raise ValueError("Account is closed")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
