from imperion_core.research.evidence import EvidenceStore, EvidenceRecord
from imperion_core.research.scenario import build_scenario
from datetime import datetime

def test_insufficient_data_decision():
    store = EvidenceStore()
    store.add(EvidenceRecord(
        id="t1",
        layer="regime",
        finding="test",
        source_exchange="binance",
        market_type="perp",
        observed_at=datetime.utcnow(),
        method="test",
        method_version="1",
        missing_minutes=10,
        coverage_minutes=5,
    ))
    sc = build_scenario(
        "BTCUSDT", store, "hyp", "up", "down", "trig", "inv", "cost"
    )
    assert sc.research_decision == "insufficient_data"
