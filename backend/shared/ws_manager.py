# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

from backend.services.marketdata_hub import MarketDataHub, get_marketdata_hub

ws_manager = get_marketdata_hub()

__all__ = ["MarketDataHub", "get_marketdata_hub", "ws_manager"]
