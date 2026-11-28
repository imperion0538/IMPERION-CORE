# IMPERION CORE

**Multi-layer research and decision system for crypto markets.**

IMPERION CORE prepares a structured research file with full evidence provenance *before* any trade consideration, then measures the outcome of that evaluation afterward.

All operations are **shadow / research-only** by default. No live orders are sent.

## Core Principles

1. **Evidence Record under every finding**  
   Every observation carries: source exchange, market type, observation time, data freshness/coverage/missing minutes, calculation method & version, supporting and weakening observations.  
   Missing data lowers confidence; it is never treated as zero.

2. **Eight Research Layers**  
   Explicitly labeled inferences. No layer claims certainty beyond its data.

   | Layer | Answers |
   |-------|---------|
   | Market Regime | Trend / range / vol expansion / stress / transition — which strategies fit? |
   | Price Structure | Multi-TF BOS/CHoCH, sweeps, FVG, AVWAP, session levels — where to seek confirmation or invalidation? |
   | Order Flow | Spot/perp CVD, aggressive pressure, absorption, price response — real buying or derivative pressure? |
   | Liquidity | Book continuity, pulled/renewed liquidity, depth, slippage — how durable is visible liquidity? |
   | Derivatives Positioning | Price–OI–funding–basis joint analysis — new risk accumulating or positions closing? |
   | Options | Term structure, vol curve, skew, expiry concentration — what risk is the market pricing? |
   | Macro & Asset Events | Data releases, ETFs, unlocks, listings, protocol events — nearby events that can invalidate technicals? |
   | Relative Strength | BTC/ETH leadership, sector comparison, correlation, divergence — is the asset strong vs its group? |

3. **Visible Data Limitations**  
   Realized liquidations ≠ estimated leverage zones. Binance liquidation stream is not a complete market total. On-chain flows require verified address labels and known coverage.

4. **Reasoned Scenario File (not a single score)**  
   For every asset:
   - Current state (regime, structure, data sufficiency)
   - Main hypothesis
   - Counter-evidence
   - Upside / downside scenarios with required conditions
   - Trigger (close, flow, or liquidity confirmation)
   - Invalidation condition
   - Cost & risk (spread, estimated slippage, vol, upcoming events)
   - Research decision: Review / Wait for confirmation / Insufficient data

   No invented probability percentages (e.g. “82% success”) without validated data.

5. **AI as Researcher and Critic**  
   Specialist components evaluate structure, flow, derivatives, and events separately. A critic component searches for counter-evidence. All calculations live in code; AI explains and reconciles contradictions. Every important sentence must be grounded in a data record.

6. **Outcome Measurement**  
   Research files are frozen at creation time, then matched to results at +15m, +1h, +4h, +24h.  
   Metrics include: did the trigger form? did invalidation occur first? favorable/adverse move size? net of fees & slippage? which regime/asset/scenario was useful? when should the system have refused to evaluate?

## Project Structure

```
src/imperion_core/
  research/
    evidence.py          # Provenance records
    layers/              # The eight layers
    scenario.py          # Scenario file builder
    measurement.py       # Outcome tracking & replay
  data/                  # Providers, health, gaps
  cli.py
docs/
tests/
```

## Quick Start

```bash
pip install -e .
python -m imperion_core research BTCUSDT --layers all
```

## Status

This repository implements the full research architecture described in the development proposal: evidence provenance, eight layers, scenario files, critic, and measurement loop. Data connectors and live streams are modular and can be extended with real exchange clients (ccxt, native WS, etc.).

**Shadow mode only.**