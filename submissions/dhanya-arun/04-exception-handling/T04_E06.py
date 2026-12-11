# T04-E06 - Custom exceptions for a bank account
#
# Define these exceptions:
#
# - `BankError(Exception)` - base class.
# - `InvalidAmountError(BankError)` and `AccountFrozenError(BankError)`.
# - `InsufficientFundsError(BankError)` - created with `(balance, amount)`, stores attributes `balance`, `amount` and `shortfall`, and has the message `Insufficient funds: balance 70.00, requested 100.00 (short by 30.00)`.
#
# Write a class `Account(owner, balance=0)` with a `frozen` flag and methods `deposit(amount)` and `withdraw(amount)`. A frozen account raises `AccountFrozenError` (message `Account of <owner> is frozen`); an amount of zero or less raises `InvalidAmountError` (message `Amount must be positive, got <amount>`); withdrawing more than the balance raises `InsufficientFundsError`. A failed operation must not change the balance.
#
# Run the script of operations below on `Account("Asha")`. Catch `InsufficientFundsError` separately (also print its `shortfall` attribute) and everything else with one `except BankError`.

class BankError(Exception):
    pass

class InvalidAmountError(BankError):
    pass

class AccountFrozenError(BankError):
    pass

class InsufficientFundsError(BankError):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        self.shortfall = amount - balance

        super().__init__(
            f"Insufficient funds: balance {balance:.2f}, "
            f"requested {amount:.2f} "
            f"(short by {self.shortfall:.2f})"
        )

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = float(balance)
        self.frozen = False

    def deposit(self, amount):
        if self.frozen:
            raise AccountFrozenError(
                f"Account of {self.owner} is frozen"
            )

        if amount <= 0:
            raise InvalidAmountError(
                f"Amount must be positive, got {amount}"
            )

        self.balance += amount

    def withdraw(self, amount):
        if self.frozen:
            raise AccountFrozenError(
                f"Account of {self.owner} is frozen"
            )

        if amount <= 0:
            raise InvalidAmountError(
                f"Amount must be positive, got {amount}"
            )

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

account = Account("Asha")

operations = [
    ("deposit", 100),
    ("withdraw", 30),
    ("withdraw", 100),
    ("deposit", -5),
    ("freeze", None),
    ("deposit", 10),
    ("withdraw", 10),
]

for action, amount in operations:
    try:
        if action == "deposit":
            account.deposit(amount)
            print(f"deposit {amount}: balance {account.balance:.2f}")

        elif action == "withdraw":
            account.withdraw(amount)
            print(f"withdraw {amount}: balance {account.balance:.2f}")

        elif action == "freeze":
            account.frozen = True
            print("freeze: account frozen")

    except InsufficientFundsError as e:
        print(f"{action} {amount}: {e.__class__.__name__}: {e}")
        print(f" shortfall attribute: {e.shortfall:.2f}")

    except BankError as e:
        print(f"{action} {amount}: {e.__class__.__name__}: {e}")