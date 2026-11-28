"""Critic component — searches for counter-evidence."""

from __future__ import annotations

from .evidence import EvidenceStore


class Critic:
    """Reviews the collected evidence and surfaces contradictions."""

    def critique(self, evidence: EvidenceStore, main_hypothesis: str) -> list[str]:
        counters: list[str] = []
        for rec in evidence.records:
            counters.extend(rec.weakening_observations)
            if rec.confidence_modifier < 0.8:
                counters.append(f"Low confidence on {rec.layer}: incomplete data")
        if not counters:
            counters.append("No strong counter-evidence found in current records")
        return counters
