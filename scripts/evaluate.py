"""Measure how well Investeeyy predicts domains and matches investors.

Uses eval/pitches.json: hand-written pitches with the correct domain, which
are never used to build the model.

Reports:
  top-1 / top-3 domain accuracy
  investor hit rate: how often the #1 investor (searched across ALL
  investors, no domain filter) actually invests in the correct domain

Run:  python scripts/evaluate.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from investeeyy import build_default_matcher  # noqa: E402


def evaluate(matcher, pitches: list[dict]) -> dict:
    top1 = top3 = inv_hit = 0
    misses = []
    for item in pitches:
        ranked = [d.domain for d in matcher.predict_domains(item["pitch"], k=3)]
        top1 += ranked[0] == item["domain"]
        top3 += item["domain"] in ranked
        if ranked[0] != item["domain"]:
            misses.append((item["domain"], ranked[0], item["pitch"]))
        best = matcher.match_investors(item["pitch"], top_k=1)[0]
        inv_hit += item["domain"] in best.investor.domains
    n = len(pitches)
    return {"n": n, "top1": top1 / n, "top3": top3 / n, "investor_hit": inv_hit / n, "misses": misses}


def main() -> None:
    pitches = json.loads((ROOT / "eval" / "pitches.json").read_text(encoding="utf-8"))["pitches"]
    result = evaluate(build_default_matcher(), pitches)
    print(f"pitches:            {result['n']}")
    print(f"top-1 domain:       {result['top1']:.0%}")
    print(f"top-3 domain:       {result['top3']:.0%}")
    print(f"#1 investor in the right domain: {result['investor_hit']:.0%}")
    if result["misses"]:
        print("\ntop-1 misses (expected -> got):")
        for want, got, pitch in result["misses"]:
            print(f"  {want} -> {got}: {pitch[:70]}")


if __name__ == "__main__":
    main()
