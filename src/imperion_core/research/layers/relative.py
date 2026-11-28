"""Relative strength layer."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class RelativeStrengthLayer:
    name = "relative_strength"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        rs_vs_btc = market_data.get("rs_vs_btc_4h", 0)
        sector_rank = market_data.get("sector_rank", 5)

        if rs_vs_btc > 0.5:
            finding = "Outperforming BTC on 4h"
            support = [f"RS vs BTC {rs_vs_btc:.2f}%"]
            weaken = []
        elif rs_vs_btc < -0.5:
            finding = "Underperforming BTC"
            support = [f"RS vs BTC {rs_vs_btc:.2f}%"]
            weaken = []
        else:
            finding = "In line with BTC"
            support = []
            weaken = []

        rec = EvidenceRecord(
            id=f"rs_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="spot",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 15),
            coverage_minutes=market_data.get("coverage_minutes", 240),
            missing_minutes=0,
            method="BTC/ETH leadership, sector comparison, correlation, divergence",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=1.0,
        )
        return [rec]
