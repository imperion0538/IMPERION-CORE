"""Derivatives positioning: price–OI–funding–basis."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class DerivativesLayer:
    name = "derivatives"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        oi_change = market_data.get("oi_change_pct_1h", 0)
        funding = market_data.get("funding_rate", 0.0001)
        basis = market_data.get("basis_bps", 0)

        if oi_change > 2 and funding > 0.0005:
            finding = "OI rising with positive funding — long positioning building"
            support = [f"OI +{oi_change:.1f}%", f"Funding {funding:.5f}"]
            weaken = ["Not proof of new longs; could be short covering"]
        elif oi_change < -1:
            finding = "OI declining — positions closing"
            support = [f"OI {oi_change:.1f}%"]
            weaken = []
        else:
            finding = "Stable derivatives positioning"
            support = [f"Basis {basis} bps"]
            weaken = []

        rec = EvidenceRecord(
            id=f"deriv_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="perp",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 30),
            coverage_minutes=market_data.get("coverage_minutes", 60),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="Joint price-OI-funding-basis analysis",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=1.0,
        )
        return [rec]
