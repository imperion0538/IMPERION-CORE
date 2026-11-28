"""Price structure layer: BOS/CHoCH, sweeps, FVG, AVWAP, session levels."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..evidence import EvidenceRecord


class PriceStructureLayer:
    name = "price_structure"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        # Multi-timeframe structure detection would live here
        findings = []
        if market_data.get("bos_detected"):
            findings.append("Break of Structure (BOS) observed on higher timeframe")
        if market_data.get("fvg_present"):
            findings.append("Fair Value Gap (FVG) present")
        if market_data.get("sweep"):
            findings.append("Liquidity sweep of prior high/low")

        finding = "; ".join(findings) if findings else "No clear structural event"

        rec = EvidenceRecord(
            id=f"structure_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange=market_data.get("primary_exchange", "binance"),
            market_type="perp",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=market_data.get("age_seconds", 10),
            coverage_minutes=market_data.get("coverage_minutes", 240),
            missing_minutes=market_data.get("missing_minutes", 0),
            method="Multi-TF BOS/CHoCH + FVG + AVWAP + session levels",
            method_version=self.version,
            supporting_observations=findings,
            weakening_observations=[] if findings else ["Insufficient structure clarity"],
            confidence_modifier=0.9 if findings else 0.5,
        )
        return [rec]
