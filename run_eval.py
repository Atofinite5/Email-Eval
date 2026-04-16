"""
run_eval.py
-----------
End-to-end evaluation driver.

For each of the 10 test scenarios, we:
  1. Generate an email with Model A (basic prompt) and Model B (advanced).
  2. Score each output on fact inclusion, tone accuracy, and quality.
  3. Save a JSON + CSV report and print a summary comparison.

Usage:
    python run_eval.py
"""
from __future__ import annotations

import csv
import json
import os
from statistics import mean
from typing import Dict, List

from data.test_cases import TEST_CASES
from src.generator import generate_email
from src.metrics import (
    evaluate_fact_score,
    evaluate_tone_score,
    evaluate_quality_score,
)

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "results")
os.makedirs(RESULTS_DIR, exist_ok=True)


def _score_one(email: str, case: Dict) -> Dict:
    return {
        "fact": evaluate_fact_score(email, case["key_facts"]),
        "tone": evaluate_tone_score(email, case["tone"]),
        "quality": evaluate_quality_score(email),
    }


def _overall(scores: Dict) -> float:
    """Equal-weighted overall score across the three metrics."""
    return round((scores["fact"] + scores["tone"] + scores["quality"]) / 3, 3)


def evaluate_strategy(strategy: str) -> List[Dict]:
    rows = []
    for case in TEST_CASES:
        email = generate_email(
            intent=case["intent"],
            key_facts=case["key_facts"],
            tone=case["tone"],
            strategy=strategy,
        )
        scores = _score_one(email, case)
        rows.append({
            "id": case["id"],
            "intent": case["intent"],
            "tone": case["tone"],
            "strategy": strategy,
            "output": email,
            "fact_score": scores["fact"],
            "tone_score": scores["tone"],
            "quality_score": scores["quality"],
            "overall": _overall(scores),
        })
    return rows


def _averages(rows: List[Dict]) -> Dict[str, float]:
    return {
        "fact": round(mean(r["fact_score"] for r in rows), 3),
        "tone": round(mean(r["tone_score"] for r in rows), 3),
        "quality": round(mean(r["quality_score"] for r in rows), 3),
        "overall": round(mean(r["overall"] for r in rows), 3),
    }


def _write_csv(path: str, rows: List[Dict]) -> None:
    fields = ["id", "strategy", "intent", "tone", "fact_score",
              "tone_score", "quality_score", "overall", "output"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r[k] for k in fields})


def main() -> None:
    print("Running evaluation on 10 scenarios × 2 strategies ...\n")
    basic_rows = evaluate_strategy("basic")
    advanced_rows = evaluate_strategy("advanced")

    all_rows = basic_rows + advanced_rows
    _write_csv(os.path.join(RESULTS_DIR, "results.csv"), all_rows)
    with open(os.path.join(RESULTS_DIR, "results.json"), "w",
              encoding="utf-8") as f:
        json.dump(all_rows, f, indent=2)

    basic_avg = _averages(basic_rows)
    advanced_avg = _averages(advanced_rows)

    print("=" * 60)
    print(f"{'Metric':<12}{'Model A (basic)':>20}{'Model B (advanced)':>22}")
    print("-" * 60)
    for metric in ("fact", "tone", "quality", "overall"):
        print(f"{metric:<12}{basic_avg[metric]:>20}{advanced_avg[metric]:>22}")
    print("=" * 60)

    winner = "Model B (advanced)" if advanced_avg["overall"] > basic_avg["overall"] else "Model A (basic)"
    delta = round(abs(advanced_avg["overall"] - basic_avg["overall"]), 3)
    print(f"\nWinner: {winner}  (Δ overall = {delta})")
    print(f"Results written to: {RESULTS_DIR}")


if __name__ == "__main__":
    main()
