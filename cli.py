"""CLI entry point for placing Binance Futures Testnet orders."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Any

from bot.client import BinanceAPIError, BinanceFuturesClient, BinanceRequestError
from bot.logging_config import LOG_FILE, setup_logging
from bot.orders import build_order_payload, place_order


def load_env_file() -> None:
    """Load key=value pairs from a local .env file when present."""
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        os.environ.setdefault(key, value)


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Place MARKET or LIMIT orders on Binance Futures Testnet."
    )
    parser.add_argument("--symbol", required=True, help="Trading pair symbol, for example BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--order-type", required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity, for example 0.001")
    parser.add_argument(
        "--price",
        help="Limit price. Required only when --order-type LIMIT is used.",
    )
    return parser


def print_order_summary(payload: dict[str, Any]) -> None:
    print("\nOrder Request Summary")
    print("-" * 40)
    print(f"Symbol      : {payload['symbol']}")
    print(f"Side        : {payload['side']}")
    print(f"Order Type  : {payload['type']}")
    print(f"Quantity    : {payload['quantity']}")
    print(f"Price       : {payload.get('price', 'N/A')}")


def print_order_response(response: dict[str, Any]) -> None:
    avg_price = response.get("avgPrice") or response.get("price") or "N/A"

    print("\nOrder Response")
    print("-" * 40)
    print(f"Order ID    : {response.get('orderId', 'N/A')}")
    print(f"Status      : {response.get('status', 'N/A')}")
    print(f"Executed Qty: {response.get('executedQty', 'N/A')}")
    print(f"Avg Price   : {avg_price}")


def main() -> int:
    logger = setup_logging()
    load_env_file()
    parser = create_parser()
    args = parser.parse_args()

    try:
        payload = build_order_payload(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
        print_order_summary(payload)

        client = BinanceFuturesClient(logger=logger)
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )

        print_order_response(response)
        print("\nResult: Order placed successfully.")
        return 0
    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\nResult: Failed. Validation error: {exc}")
    except BinanceAPIError as exc:
        print(f"\nResult: Failed. Binance API error: {exc}")
    except BinanceRequestError as exc:
        print(f"\nResult: Failed. Network error: {exc}")
    except Exception as exc:  # pragma: no cover
        logger.exception("Unexpected error: %s", exc)
        print(f"\nResult: Failed. Unexpected error: {exc}")

    print(f"Check logs for more details: {LOG_FILE}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
