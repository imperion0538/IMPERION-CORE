"""Market data providers — multi-exchange stubs."""

from __future__ import annotations

from typing import Any


class MarketDataProvider:
    """Fetches normalized market data for the research layers.

    Replace the methods with real ccxt / native WS / REST clients.
    """

    def __init__(self, primary_exchange: str = "binance") -> None:
        self.primary_exchange = primary_exchange

    def get_snapshot(self, asset: str) -> dict[str, Any]:
        """Return a normalized snapshot. In production this aggregates multiple venues."""
        # Demo data — replace with live fetches
        return {
            "primary_exchange": self.primary_exchange,
            "age_seconds": 2.0,
            "coverage_minutes": 60,
            "missing_minutes": 0,
            "realized_vol_1h": 0.018,
            "adx": 22,
            "bos_detected": False,
            "fvg_present": True,
            "sweep": False,
            "cvd_delta_15m": 150.0,
            "aggressive_buy_ratio": 0.58,
            "depth_usd_10bps": 1_200_000,
            "book_gaps_last_5m": 0,
            "oi_change_pct_1h": 0.8,
            "funding_rate": 0.00012,
            "basis_bps": 5,
            "25d_skew": -0.02,
            "term_structure_slope": 0.01,
            "options_coverage": 0.7,
            "upcoming_events": [],
            "rs_vs_btc_4h": 0.3,
            "sector_rank": 3,
        }
