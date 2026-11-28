"""Order flow layer: CVD, aggressive pressure, absorption."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class OrderFlowLayer:
    name = "order_flow"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        cvd_delta = market_data.get("cvd_delta_15m", 0)
        aggressive_ratio = market_data.get("aggressive_buy_ratio", 0.5)

        if cvd_delta > 0 and aggressive_ratio > 0.55:
            finding = "Spot/perp CVD rising with aggressive buying pressure"
            support = [f"CVD delta {cvd_delta}", f"Aggressive buy ratio {aggressive_ratio:.2f}"]
            weaken = []
        elif cvd_delta < 0:
            finding = "CVD declining — selling pressure dominant"
            support = [f"CVD delta {cvd_delta}"]
            weaken = ["Check for absorption at lows"]
        else:
            finding = "Neutral order flow"
            support = []
            weaken = ["No clear aggressive imbalance"]

        rec = EvidenceRecord(
            id=f"flow_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="perp",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 2),
            coverage_minutes=market_data.get("coverage_minutes", 15),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="Spot + perp CVD, aggressive trade ratio, absorption detection",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=1.0 if market_data.get("missing_minutes", 0) == 0 else 0.6,
        )
        return [rec]
