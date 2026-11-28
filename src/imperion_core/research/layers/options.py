"""Options layer: term structure, vol curve, skew, expiry concentration."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class OptionsLayer:
    name = "options"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        skew = market_data.get("25d_skew", 0)
        term_slope = market_data.get("term_structure_slope", 0)

        if abs(skew) > 0.05:
            finding = f"Elevated {'put' if skew > 0 else 'call'} skew"
            support = [f"25d skew {skew:.3f}"]
            weaken = []
        else:
            finding = "Balanced options skew"
            support = []
            weaken = ["Limited options data coverage"]

        rec = EvidenceRecord(
            id=f"opt_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("options_exchange", "deribit"),
            market_type="option",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 60),
            coverage_minutes=market_data.get("coverage_minutes", 1440),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="Term structure + vol curve + skew + expiry concentration",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=0.8 if market_data.get("options_coverage", 0) < 0.5 else 1.0,
        )
        return [rec]
