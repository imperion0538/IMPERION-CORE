"""Data health and gap tracking."""

from __future__ import annotations

from typing import Any


class DataHealth:
    """Reports freshness, coverage, and known limitations."""

    def assess(self, snapshot: dict[str, Any]) -> dict[str, Any]:
        missing = snapshot.get("missing_minutes", 0)
        age = snapshot.get("age_seconds", 999)
        return {
            "healthy": missing == 0 and age < 30,
            "missing_minutes": missing,
            "age_seconds": age,
            "limitations": [
                "Binance liquidation stream may miss events (1s symbol throttle)",
                "On-chain netflow requires verified address labels",
                "Options coverage varies by asset",
            ] if not (missing == 0 and age < 10) else [],
        }
