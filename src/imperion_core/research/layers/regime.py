"""Market regime layer."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class RegimeLayer:
    """Detects trend, range, volatility expansion, stress, and transition regimes."""

    name = "regime"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        """Placeholder analysis. In production this uses ATR, ADX, realized vol, etc."""
        # Example logic (to be replaced with real calculations)
        vol = market_data.get("realized_vol_1h", 0.02)
        trend_strength = market_data.get("adx", 20)

        if vol > 0.05:
            finding = "Volatility expansion / stress regime"
            support = ["Elevated 1h realized volatility"]
            weaken = []
        elif trend_strength > 25:
            finding = "Trending regime"
            support = [f"ADX {trend_strength}"]
            weaken = []
        else:
            finding = "Range / low-volatility regime"
            support = ["ADX below 25"]
            weaken = ["Possible transition"]

        rec = EvidenceRecord(
            id=f"regime_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="perp",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 5),
            coverage_minutes=market_data.get("coverage_minutes", 60),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="ADX + realized vol heuristic",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=1.0 if market_data.get("missing_minutes", 0) == 0 else 0.7,
        )
        return [rec]
