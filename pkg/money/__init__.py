from decimal import Decimal, ROUND_HALF_UP


def to_minor_units(amount: Decimal, scale: int = 2) -> int:
    quantized = amount.quantize(Decimal(10) ** -scale, rounding=ROUND_HALF_UP)
    return int(quantized.scaleb(scale))


def from_minor_units(value: int, scale: int = 2) -> Decimal:
    return (Decimal(value).scaleb(-scale)).quantize(Decimal(10) ** -scale)
