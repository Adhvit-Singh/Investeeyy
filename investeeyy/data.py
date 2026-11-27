"""Loads and validates the investor dataset (data/investors.json).

Every investor in the file is fictional. See scripts/generate_investors.py.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from .domains import DOMAINS

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "investors.json"

STAGES = ("Pre-seed", "Seed", "Series A", "Series B")


@dataclass(frozen=True)
class PortfolioCompany:
    name: str
    description: str
    domain: str


@dataclass(frozen=True)
class Investor:
    id: str
    name: str
    firm: str
    location: str
    email: str
    domains: tuple[str, ...]
    stages: tuple[str, ...]
    check_size: str
    years_investing: int
    deals: int
    thesis: str
    portfolio: tuple[PortfolioCompany, ...] = field(default_factory=tuple)


class DataError(ValueError):
    pass


def _parse(raw: dict) -> Investor:
    domains = tuple(raw["domains"])
    unknown = [d for d in domains if d not in DOMAINS]
    if unknown:
        raise DataError(f"{raw['id']}: unknown domains {unknown}")
    stages = tuple(raw["stages"])
    if any(s not in STAGES for s in stages):
        raise DataError(f"{raw['id']}: unknown stage in {stages}")
    portfolio = tuple(PortfolioCompany(**p) for p in raw["portfolio"])
    if not portfolio:
        raise DataError(f"{raw['id']}: empty portfolio")
    return Investor(
        id=raw["id"],
        name=raw["name"],
        firm=raw["firm"],
        location=raw["location"],
        email=raw["email"],
        domains=domains,
        stages=stages,
        check_size=raw["check_size"],
        years_investing=int(raw["years_investing"]),
        deals=int(raw["deals"]),
        thesis=raw["thesis"],
        portfolio=portfolio,
    )


def load_investors(path: Path | str = DEFAULT_PATH) -> list[Investor]:
    with open(path, encoding="utf-8") as f:
        payload = json.load(f)
    investors = [_parse(r) for r in payload["investors"]]
    ids = [i.id for i in investors]
    if len(ids) != len(set(ids)):
        raise DataError("duplicate investor ids")
    return investors
