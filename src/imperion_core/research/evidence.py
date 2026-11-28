"""Evidence records — every finding carries provenance."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


class EvidenceRecord(BaseModel):
    """A single observation with full provenance."""

    id: str
    layer: str
    finding: str
    source_exchange: str
    market_type: Literal["spot", "perp", "option", "futures", "unknown"]
    observed_at: datetime
    data_freshness_seconds: Optional[float] = None
    coverage_minutes: Optional[float] = None
    missing_minutes: Optional[float] = None
    method: str
    method_version: str
    supporting_observations: list[str] = Field(default_factory=list)
    weakening_observations: list[str] = Field(default_factory=list)
    confidence_modifier: float = 1.0  # <1 when data is incomplete
    raw_payload: Optional[dict[str, Any]] = None

    def is_sufficient(self, min_coverage_minutes: float = 5.0) -> bool:
        if self.missing_minutes is None:
            return True
        return self.coverage_minutes is not None and self.coverage_minutes >= min_coverage_minutes


class EvidenceStore:
    """In-memory (or persistent) store of evidence records for a research session."""

    def __init__(self) -> None:
        self.records: list[EvidenceRecord] = []

    def add(self, record: EvidenceRecord) -> None:
        self.records.append(record)

    def by_layer(self, layer: str) -> list[EvidenceRecord]:
        return [r for r in self.records if r.layer == layer]

    def summary(self) -> dict[str, Any]:
        return {
            "total": len(self.records),
            "by_layer": {layer: len(self.by_layer(layer)) for layer in {r.layer for r in self.records}},
            "insufficient": sum(1 for r in self.records if not r.is_sufficient()),
        }
