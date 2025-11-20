from decimal import Decimal

from .models import Account
from pkg.money import to_minor_units
from internal.core.ledger.service import add_entry


# Demo amaçlı in-memory store
_ACCOUNTS: dict[str, Account] = {
    "demo-1": Account(
        id="demo-1",
        owner_name="Demo Kullanıcı 1",
        balance_minor=to_minor_units(Decimal("100.00")),
    ),
    "demo-2": Account(
        id="demo-2",
        owner_name="Demo Kullanıcı 2",
        balance_minor=to_minor_units(Decimal("50.00")),
    ),
}


def get_account(account_id: str) -> Account | None:
    return _ACCOUNTS.get(account_id)


def transfer(from_account_id: str, to_account_id: str, amount: Decimal, currency: str = "TRY") -> None:
    if from_account_id == to_account_id:
        raise ValueError("Kaynak ve hedef hesap aynı olamaz")

    from_account = get_account(from_account_id)
    to_account = get_account(to_account_id)

    if from_account is None or to_account is None:
        raise ValueError("Hesap bulunamadı")

    amount_minor = to_minor_units(amount)

    if from_account.balance_minor < amount_minor:
        raise ValueError("Yetersiz bakiye")

    from_account.balance_minor -= amount_minor
    to_account.balance_minor += amount_minor

    add_entry(
        from_account_id=from_account_id,
        to_account_id=to_account_id,
        amount_minor=amount_minor,
        currency=currency,
    )
