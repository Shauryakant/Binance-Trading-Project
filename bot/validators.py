"""Validation helpers for CLI inputs."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    cleaned = symbol.strip().upper()
    if not cleaned or not cleaned.isalnum():
        raise ValueError("Symbol must be a non-empty alphanumeric value, for example BTCUSDT.")
    return cleaned


def validate_side(side: str) -> str:
    cleaned = side.strip().upper()
    if cleaned not in VALID_SIDES:
        raise ValueError("Side must be either BUY or SELL.")
    return cleaned


def validate_order_type(order_type: str) -> str:
    cleaned = order_type.strip().upper()
    if cleaned not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be either MARKET or LIMIT.")
    return cleaned


def validate_quantity(quantity: str | float) -> str:
    return _validate_positive_decimal(quantity, field_name="Quantity")


def validate_price(price: str | float | None, order_type: str) -> str | None:
    if order_type != "LIMIT":
        return None

    if price in (None, ""):
        raise ValueError("Price is required for LIMIT orders.")

    return _validate_positive_decimal(price, field_name="Price")


def _validate_positive_decimal(value: str | float, field_name: str) -> str:
    try:
        decimal_value = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"{field_name} must be a valid number.") from exc

    if decimal_value <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return format(decimal_value.normalize(), "f")

