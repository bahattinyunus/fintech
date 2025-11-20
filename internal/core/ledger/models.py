from dataclasses import dataclass
from datetime import datetime


@dataclass
class LedgerEntry:
    id: str
    from_account_id: str
    to_account_id: str
    amount_minor: int
    currency: str
    created_at: datetime
