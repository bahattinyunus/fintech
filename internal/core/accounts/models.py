from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Account:
    id: str
    owner_name: str
    balance_minor: int  # kuruş/cent cinsinden
    currency: str = "TRY"

    @property
    def balance(self) -> Decimal:
        from pkg.money import from_minor_units

        return from_minor_units(self.balance_minor)
