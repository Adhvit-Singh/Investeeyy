"""Pitch -> domains -> investors.

1. Domain prediction: the pitch and every domain description are embedded
   with the same sentence model. Domains are ranked by cosine similarity.
   Each domain is also backed by example startups from the investors'
   portfolios, which gives the model more than one sentence per domain.

2. Investor matching: each investor is embedded twice: their thesis and
   every portfolio company. An investor's score is the average of
   (pitch vs thesis) and (pitch vs their closest portfolio company), so an
   investor who backed something similar to your idea ranks higher.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

import numpy as np

from .data import Investor
from .domains import DOMAINS
from .embedder import Embedder

DESCRIPTION_WEIGHT = 0.5  # domain score = mix of description and example similarity
EXAMPLES_PER_DOMAIN = 3  # average the top-k most similar examples
THESIS_WEIGHT = 0.5  # investor score = mix of thesis and closest portfolio company


@dataclass(frozen=True)
class DomainPrediction:
    domain: str
    similarity: float  # cosine similarity, higher is better (about -1..1)


@dataclass(frozen=True)
class InvestorMatch:
    investor: Investor
    score: float
    thesis_similarity: float
    closest_company: str
    closest_company_similarity: float


class Matcher:
    def __init__(self, embedder: Embedder, investors: Sequence[Investor]):
        self.embedder = embedder
        self.investors = list(investors)

        self.domain_names = list(DOMAINS)
        self._domain_vecs = embedder.embed(list(DOMAINS.values()))

        # Example startups grouped by domain (from the portfolios).
        examples: dict[str, list[str]] = {d: [] for d in self.domain_names}
        seen: set[str] = set()
        for inv in self.investors:
            for company in inv.portfolio:
                if company.name not in seen:
                    seen.add(company.name)
                    examples[company.domain].append(company.description)
        self._example_vecs = {d: embedder.embed(texts) for d, texts in examples.items() if texts}

        self._thesis_vecs = embedder.embed([i.thesis for i in self.investors])
        self._portfolio_vecs = [embedder.embed([c.description for c in i.portfolio]) for i in self.investors]

    # ----- domains -------------------------------------------------------

    def _embed_pitch(self, pitch: str) -> np.ndarray:
        pitch = (pitch or "").strip()
        if not pitch:
            raise ValueError("pitch must not be empty")
        return self.embedder.embed([pitch])[0]

    def domain_scores(self, pitch: str) -> list[DomainPrediction]:
        p = self._embed_pitch(pitch)
        desc_sims = self._domain_vecs @ p
        out = []
        for idx, name in enumerate(self.domain_names):
            score = float(desc_sims[idx])
            ex = self._example_vecs.get(name)
            if ex is not None and len(ex):
                top = np.sort(ex @ p)[::-1][:EXAMPLES_PER_DOMAIN]
                score = DESCRIPTION_WEIGHT * score + (1 - DESCRIPTION_WEIGHT) * float(top.mean())
            out.append(DomainPrediction(name, score))
        out.sort(key=lambda d: d.similarity, reverse=True)
        return out

    def predict_domains(self, pitch: str, k: int = 3) -> list[DomainPrediction]:
        return self.domain_scores(pitch)[:k]

    # ----- investors -----------------------------------------------------

    def match_investors(
        self,
        pitch: str,
        domain: str | None = None,
        stages: Iterable[str] | None = None,
        top_k: int = 5,
    ) -> list[InvestorMatch]:
        if domain is not None and domain not in DOMAINS:
            raise ValueError(f"unknown domain: {domain}")
        stage_set = set(stages) if stages else None
        p = self._embed_pitch(pitch)

        results = []
        for idx, inv in enumerate(self.investors):
            if domain is not None and domain not in inv.domains:  # exact match, no substrings
                continue
            if stage_set and not stage_set.intersection(inv.stages):
                continue
            thesis_sim = float(self._thesis_vecs[idx] @ p)
            company_sims = self._portfolio_vecs[idx] @ p
            best = int(np.argmax(company_sims))
            best_sim = float(company_sims[best])
            score = THESIS_WEIGHT * thesis_sim + (1 - THESIS_WEIGHT) * best_sim
            results.append(InvestorMatch(inv, score, thesis_sim, inv.portfolio[best].name, best_sim))

        results.sort(key=lambda m: m.score, reverse=True)
        return results[:top_k]
