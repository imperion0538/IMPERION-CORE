"""CLI entry point."""

from __future__ import annotations

import argparse
import json
from datetime import datetime

from .data.providers import MarketDataProvider
from .data.health import DataHealth
from .research.evidence import EvidenceStore
from .research.layers import ALL_LAYERS
from .research.scenario import build_scenario
from .research.critic import Critic


def run_research(asset: str) -> dict:
    provider = MarketDataProvider()
    snapshot = provider.get_snapshot(asset)
    health = DataHealth().assess(snapshot)

    store = EvidenceStore()
    for LayerCls in ALL_LAYERS:
        layer = LayerCls()
        for rec in layer.analyze(asset, snapshot):
            store.add(rec)

    critic = Critic()
    counters = critic.critique(store, "Bullish continuation on structure + flow")

    scenario = build_scenario(
        asset=asset,
        evidence=store,
        main_hypothesis="Price structure and order flow support further upside",
        upside="Continuation above session VWAP with rising CVD",
        downside="Rejection at FVG with declining CVD and OI flush",
        trigger="Close above recent swing high + CVD confirmation",
        invalidation="Close below prior swing low or CVD divergence",
        cost_and_risk=f"Spread/slippage low; health: {health['healthy']}",
    )

    return {
        "asset": asset,
        "generated_at": datetime.utcnow().isoformat(),
        "data_health": health,
        "evidence_summary": store.summary(),
        "critic_notes": counters,
        "scenario": scenario.model_dump(mode="json"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="IMPERION CORE research CLI")
    parser.add_argument("command", choices=["research"])
    parser.add_argument("asset", help="Asset symbol, e.g. BTCUSDT")
    args = parser.parse_args()

    if args.command == "research":
        result = run_research(args.asset)
        print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
