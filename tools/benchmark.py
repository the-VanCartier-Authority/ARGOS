"""Summarize locally collected repair evaluations."""
import argparse
import json
import statistics
from pathlib import Path

def summarize(records: list[dict]) -> dict:
    times = [float(r["elapsed_seconds"]) for r in records if isinstance(r.get("elapsed_seconds"), (int, float))]
    return {
        "tasks": len(records),
        "passed": sum(bool(r.get("passed", False)) for r in records),
        "pass_rate": (sum(bool(r.get("passed", False)) for r in records) / len(records)) if records else 0.0,
        "mean_elapsed_seconds": statistics.mean(times) if times else None,
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("results_jsonl", type=Path)
    args = parser.parse_args()
    records = [json.loads(line) for line in args.results_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps(summarize(records), indent=2))
