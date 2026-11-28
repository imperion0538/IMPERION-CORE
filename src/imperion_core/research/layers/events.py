"""Macro and asset events layer."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from ..evidence import EvidenceRecord


class EventsLayer:
    name = "events"
    version = "1.0.0"

    def analyze(self, asset: str, market_data: dict[str, Any]) -> list[EvidenceRecord]:
        upcoming = market_data.get("upcoming_events", [])
        near_events = [e for e in upcoming if e.get("hours_away", 999) < 24]

        if near_events:
            finding = f"{len(near_events)} high-impact event(s) within 24h"
            support = [e.get("name", "event") for e in near_events]
            weaken = ["Event risk can invalidate pure technical setups"]
        else:
            finding = "No major events in next 24h"
            support = []
            weaken = []

        rec = EvidenceRecord(
            id=f"events_{asset}_{datetime.utcnow().isoformat()}",
            layer=self.name,
            finding=finding,
            source_exchange="calendar",
            market_type="unknown",
            observed_at=datetime.utcnow(),
            data_freshness_seconds=300,
            coverage_minutes=1440,
            missing_minutes=0,
            method="Macro calendar + asset-specific events (unlocks, listings, protocol)",
            method_version=self.version,
            supporting_observations=support,
            weakening_observations=weaken,
            confidence_modifier=1.0,
        )
        return [rec]
