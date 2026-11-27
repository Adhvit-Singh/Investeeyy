"""Optional REST API for Investeeyy.

Run:  uvicorn api:app --reload
Docs: http://127.0.0.1:8000/docs

The Streamlit app does not need this. It calls the matcher directly.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, Field

from investeeyy import DOMAINS, Matcher, build_default_matcher
from investeeyy.data import STAGES

app = FastAPI(title="Investeeyy API", version="1.0.0")


@lru_cache(maxsize=1)
def get_matcher() -> Matcher:
    return build_default_matcher()


MatcherDep = Annotated[Matcher, Depends(get_matcher)]


class PitchIn(BaseModel):
    description: str = Field(..., min_length=1, max_length=5000)


class MatchIn(PitchIn):
    domain: str | None = None
    stages: list[str] | None = None
    top_k: int = Field(5, ge=1, le=20)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/domains")
def domains() -> dict:
    return {"domains": list(DOMAINS), "stages": list(STAGES)}


@app.post("/predict")
def predict(body: PitchIn, matcher: MatcherDep) -> dict:
    if not body.description.strip():
        raise HTTPException(400, "description must not be empty")
    preds = matcher.predict_domains(body.description, k=3)
    return {"domains": [{"domain": p.domain, "similarity": round(p.similarity, 4)} for p in preds]}


@app.post("/match")
def match(body: MatchIn, matcher: MatcherDep) -> dict:
    if not body.description.strip():
        raise HTTPException(400, "description must not be empty")
    if body.domain is not None and body.domain not in DOMAINS:
        raise HTTPException(400, f"unknown domain: {body.domain}")
    if body.stages and any(s not in STAGES for s in body.stages):
        raise HTTPException(400, f"stages must be from {list(STAGES)}")
    matches = matcher.match_investors(body.description, body.domain, body.stages, body.top_k)
    return {
        "investors": [
            {
                "id": m.investor.id,
                "name": m.investor.name,
                "firm": m.investor.firm,
                "domains": list(m.investor.domains),
                "stages": list(m.investor.stages),
                "check_size": m.investor.check_size,
                "location": m.investor.location,
                "email": m.investor.email,
                "score": round(m.score, 4),
                "thesis_similarity": round(m.thesis_similarity, 4),
                "closest_company": m.closest_company,
                "closest_company_similarity": round(m.closest_company_similarity, 4),
            }
            for m in matches
        ]
    }
