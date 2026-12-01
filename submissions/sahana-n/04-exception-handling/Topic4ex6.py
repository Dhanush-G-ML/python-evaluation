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

        message = (
            f"Insufficient funds: balance {balance:.2f}, "
            f"requested {amount:.2f} "
            f"(short by {self.shortfall:.2f})"
        )

        super().__init__(message)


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
            raise InsufficientFundsError(
                self.balance,
                amount
            )

        self.balance -= amount


def main():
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
            if action == "freeze":
                account.frozen = True
                print("freeze: account frozen")
                continue

            getattr(account, action)(amount)

            print(
                f"{action} {amount}: "
                f"balance {account.balance:.2f}"
            )

        except InsufficientFundsError as exc:
            print(
                f"{action} {amount}: "
                f"{type(exc).__name__}: {exc}"
            )
            print(
                f" shortfall attribute: "
                f"{exc.shortfall:.2f}"
            )

        except BankError as exc:
            print(
                f"{action} {amount}: "
                f"{type(exc).__name__}: {exc}"
            )


if __name__ == "__main__":
    main()