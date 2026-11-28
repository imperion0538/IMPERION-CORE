"""Liquidity layer: book continuity, depth, slippage estimates."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class LiquidityLayer:
    name = "liquidity"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        depth_usd = market_data.get("depth_usd_10bps", 500_000)
        book_gaps = market_data.get("book_gaps_last_5m", 0)

        if book_gaps > 3:
            finding = "Liquidity pulled / discontinuous book"
            support = [f"{book_gaps} gaps in last 5m"]
            weaken = []
        elif depth_usd > 1_000_000:
            finding = "Deep and continuous liquidity"
            support = [f"Depth within 10bps: ${depth_usd:,.0f}"]
            weaken = []
        else:
            finding = "Moderate liquidity — monitor slippage"
            support = [f"Depth ${depth_usd:,.0f}"]
            weaken = ["Higher estimated slippage on larger size"]

        rec = EvidenceRecord(
            id=f"liq_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="perp",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 1),
            coverage_minutes=market_data.get("coverage_minutes", 5),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="Order book continuity + depth + estimated slippage",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=0.95 if book_gaps == 0 else 0.7,
        )
        return [rec]
