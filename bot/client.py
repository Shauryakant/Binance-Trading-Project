"""Binance Futures Testnet API wrapper."""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
import time
from typing import Any
from urllib.parse import urlencode

import requests


class BinanceAPIError(Exception):
    """Raised when Binance returns an API error."""


class BinanceRequestError(Exception):
    """Raised when a network or request error occurs."""


class BinanceFuturesClient:
    """Minimal client for Binance USDT-M Futures Testnet."""

    def __init__(
        self,
        api_key: str | None = None,
        api_secret: str | None = None,
        base_url: str = "https://testnet.binancefuture.com",
        timeout: int = 10,
        logger: logging.Logger | None = None,
    ) -> None:
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.logger = logger or logging.getLogger("trading_bot")
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key or ""})

        if not self.api_key or not self.api_secret:
            raise ValueError(
                "Missing Binance API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET."
            )

    def place_order(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Send a signed order request to Binance Futures."""
        return self._request("POST", "/fapi/v1/order", signed=True, params=payload)

    def _request(
        self,
        method: str,
        endpoint: str,
        signed: bool = False,
        params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        params = params.copy() if params else {}

        if signed:
            params["timestamp"] = int(time.time() * 1000)
            params["recvWindow"] = 5000
            params["signature"] = self._sign(params)

        url = f"{self.base_url}{endpoint}"
        self.logger.info("API request | method=%s | url=%s | params=%s", method, url, params)

        try:
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                timeout=self.timeout,
            )
            self.logger.info(
                "API response | status_code=%s | body=%s",
                response.status_code,
                response.text,
            )
        except requests.exceptions.RequestException as exc:
            message = f"Network/request failure while calling Binance API: {exc}"
            self.logger.exception(message)
            raise BinanceRequestError(message) from exc

        try:
            data = response.json()
        except ValueError:
            data = {"raw_response": response.text}

        if not response.ok:
            if isinstance(data, dict) and "code" in data and "msg" in data:
                message = f"Binance API error {data.get('code')}: {data.get('msg')}"
                self.logger.error(message)
                raise BinanceAPIError(message)

            message = f"Unexpected Binance HTTP error {response.status_code}: {response.text}"
            self.logger.error(message)
            raise BinanceRequestError(message)

        if isinstance(data, dict) and data.get("code", 0) not in (0, None):
            message = f"Binance API error {data.get('code')}: {data.get('msg')}"
            self.logger.error(message)
            raise BinanceAPIError(message)

        return data

    def _sign(self, params: dict[str, Any]) -> str:
        query_string = urlencode(params, doseq=True)
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
