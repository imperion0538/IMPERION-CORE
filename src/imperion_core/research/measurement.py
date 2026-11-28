"""Outcome measurement — freeze research files and compare to later results."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional
from pydantic import BaseModel

from .scenario import ScenarioFile


class OutcomeRecord(BaseModel):
    scenario_id: str
    asset: str
    frozen_at: datetime
    horizon: str  # "15m", "1h", "4h", "24h"
    price_at_freeze: float
    price_at_horizon: Optional[float] = None
    trigger_occurred: Optional[bool] = None
    invalidation_occurred_first: Optional[bool] = None
    favorable_move_bps: Optional[float] = None
    adverse_move_bps: Optional[float] = None
    net_after_costs_bps: Optional[float] = None
    notes: str = ""


class OutcomeTracker:
    """Tracks frozen scenarios and their later outcomes."""

    def __init__(self) -> None:
        self.frozen: dict[str, ScenarioFile] = {}
        self.outcomes: list[OutcomeRecord] = []

    def freeze(self, scenario: ScenarioFile, price: float) -> str:
        sid = f"{scenario.asset}_{scenario.created_at.isoformat()}"
        self.frozen[sid] = scenario
        # In a real system this would persist to disk/DB
        return sid

    def record_outcome(
        self,
        scenario_id: str,
        horizon: str,
        price_at_horizon: float,
        trigger_occurred: bool,
        invalidation_first: bool,
        favorable_bps: float,
        adverse_bps: float,
        costs_bps: float = 5.0,
    ) -> OutcomeRecord:
        scenario = self.frozen[scenario_id]
        net = favorable_bps - adverse_bps - costs_bps
        rec = OutcomeRecord(
            scenario_id=scenario_id,
            asset=scenario.asset,
            frozen_at=scenario.created_at,
            horizon=horizon,
            price_at_freeze=0.0,  # would be stored at freeze time
            price_at_horizon=price_at_horizon,
            trigger_occurred=trigger_occurred,
            invalidation_occurred_first=invalidation_first,
            favorable_move_bps=favorable_bps,
            adverse_move_bps=adverse_bps,
            net_after_costs_bps=net,
        )
        self.outcomes.append(rec)
        return rec

    def summary_by_horizon(self) -> dict:
        from collections import defaultdict
        buckets = defaultdict(list)
        for o in self.outcomes:
            buckets[o.horizon].append(o)
        return {
            h: {
                "count": len(recs),
                "avg_net_bps": sum(r.net_after_costs_bps or 0 for r in recs) / len(recs) if recs else 0,
                "trigger_rate": sum(1 for r in recs if r.trigger_occurred) / len(recs) if recs else 0,
            }
            for h, recs in buckets.items()
        }
