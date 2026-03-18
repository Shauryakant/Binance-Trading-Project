"""Order placement logic."""

from __future__ import annotations

from typing import Any

from bot.client import BinanceAPIError, BinanceFuturesClient, BinanceRequestError
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def build_order_payload(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str | float,
    price: str | float | None = None,
) -> dict[str, Any]:
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price(price, validated_order_type)

    payload: dict[str, Any] = {
        "symbol": validated_symbol,
        "side": validated_side,
        "type": validated_order_type,
        "quantity": validated_quantity,
        "newOrderRespType": "RESULT",
    }

    if validated_order_type == "LIMIT":
        payload["price"] = validated_price
        payload["timeInForce"] = "GTC"

    return payload


def place_order(
    client: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: str | float,
    price: str | float | None = None,
) -> dict[str, Any]:
    payload = build_order_payload(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )

    try:
        return client.place_order(payload)
    except (BinanceAPIError, BinanceRequestError):
        raise

