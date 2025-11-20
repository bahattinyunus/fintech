from datetime import datetime
import uuid

from .models import LedgerEntry


_LEDGER: list[LedgerEntry] = []


def add_entry(from_account_id: str, to_account_id: str, amount_minor: int, currency: str) -> LedgerEntry:
    entry = LedgerEntry(
        id=str(uuid.uuid4()),
        from_account_id=from_account_id,
        to_account_id=to_account_id,
        amount_minor=amount_minor,
        currency=currency,
        created_at=datetime.utcnow(),
    )
    _LEDGER.append(entry)
    return entry


def list_entries_for_account(account_id: str) -> list[LedgerEntry]:
    return [e for e in _LEDGER if e.from_account_id == account_id or e.to_account_id == account_id]
