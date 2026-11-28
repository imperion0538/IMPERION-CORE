"""Reasoned scenario file — replaces a single score."""

from __future__ import annotations

from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, Field

from .evidence import EvidenceStore


class ScenarioFile(BaseModel):
    """Structured research output for one asset."""

    asset: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    current_state: str
    main_hypothesis: str
    counter_evidence: list[str] = Field(default_factory=list)
    upside_scenario: str
    downside_scenario: str
    trigger: str
    invalidation: str
    cost_and_risk: str
    research_decision: Literal["review", "wait_for_confirmation", "insufficient_data"]
    evidence_summary: dict = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)


def build_scenario(
    asset: str,
    evidence: EvidenceStore,
    main_hypothesis: str,
    upside: str,
    downside: str,
    trigger: str,
    invalidation: str,
    cost_and_risk: str,
) -> ScenarioFile:
    """Build a scenario file from collected evidence.

    Decision logic is conservative: insufficient data or strong counter-evidence
    leads to 'insufficient_data' or 'wait_for_confirmation'.
    """
    summary = evidence.summary()
    insufficient = summary.get("insufficient", 0) > 0 or summary.get("total", 0) < 3

    if insufficient:
        decision = "insufficient_data"
        current = "Data coverage incomplete — findings have reduced confidence."
    elif any("weaken" in str(r.weakening_observations).lower() for r in evidence.records):
        decision = "wait_for_confirmation"
        current = "Mixed evidence; counter-observations present."
    else:
        decision = "review"
        current = "Evidence supports further review of the main hypothesis."

    return ScenarioFile(
        asset=asset,
        current_state=current,
        main_hypothesis=main_hypothesis,
        counter_evidence=[obs for r in evidence.records for obs in r.weakening_observations],
        upside_scenario=upside,
        downside_scenario=downside,
        trigger=trigger,
        invalidation=invalidation,
        cost_and_risk=cost_and_risk,
        research_decision=decision,
        evidence_summary=summary,
    )
