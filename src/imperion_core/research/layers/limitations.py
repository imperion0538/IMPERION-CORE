"""Documented limitations for liquidation and on-chain data."""

LIQUIDATION_LIMITATIONS = [
    "Binance liquidation stream (forceOrder) delivers at most one event per symbol per 1000ms.",
    "Do not present the stream as a complete market-wide liquidation total.",
    "Hypothetical leverage zones from open interest distributions are estimates, not realized liquidations.",
]

ONCHAIN_LIMITATIONS = [
    "Exchange net flow requires verified address labels and a provider with known coverage.",
    "Current BTC network metrics do not satisfy this requirement.",
    "Ethereum data access issues must be resolved before relying on ETH on-chain flows.",
]

def get_limitations() -> dict:
    return {
        "liquidations": LIQUIDATION_LIMITATIONS,
        "onchain": ONCHAIN_LIMITATIONS,
    }
