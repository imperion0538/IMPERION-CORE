"""Example: run the full research pipeline and print a scenario file."""

from imperion_core.cli import run_research
import json

if __name__ == "__main__":
    result = run_research("BTCUSDT")
    print(json.dumps(result, indent=2, default=str))
