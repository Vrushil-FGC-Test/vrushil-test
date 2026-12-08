"""Account records and lookup."""
from dataclasses import dataclass


class AccountNotFound(Exception):
    pass


@dataclass
class Account:
    id: str
    owner_email: str
    balance_cents: int = 0
    frozen: bool = False


class AccountStore:
    """In-memory account store used by the service and the tests."""

    def __init__(self):
        self._accounts: dict[str, Account] = {}

    def add(self, account: Account) -> None:
        self._accounts[account.id] = account

    def get(self, account_id: str) -> Account | None:
        """Return the account, or None if there is no such account."""
        return self._accounts.get(account_id)

    def remove(self, account_id: str) -> Account | None:
        """Remove an account and return it, or None if it was not stored."""
        return self._accounts.pop(account_id, None)

    def exists(self, account_id: str) -> bool:
        """True if an account with this id is stored."""
        return account_id in self._accounts

    def list_ids(self) -> list[str]:
        """All stored account ids, sorted, for admin listings and exports."""
        return sorted(self._accounts)

    def count(self) -> int:
        """How many accounts are stored."""
        return len(self._accounts)

    def find_by_owner(self, owner_email: str) -> list[Account]:
        """Accounts whose owner matches, case-insensitively, in id order."""
        wanted = owner_email.strip().lower()
        return [
            account
            for account_id, account in sorted(self._accounts.items())
            if account.owner_email.strip().lower() == wanted
        ]
