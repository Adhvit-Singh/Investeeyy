import pytest
from fastapi.testclient import TestClient

import api


@pytest.fixture
def client(matcher):
    api.app.dependency_overrides[api.get_matcher] = lambda: matcher
    yield TestClient(api.app)
    api.app.dependency_overrides.clear()


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_predict(client):
    r = client.post("/predict", json={"description": "crop yield prediction for farmers"})
    assert r.status_code == 200
    assert len(r.json()["domains"]) == 3


def test_predict_blank_is_400(client):
    assert client.post("/predict", json={"description": "   "}).status_code == 400


def test_match_with_filters(client):
    r = client.post(
        "/match",
        json={"description": "payments app", "domain": "FinTech", "top_k": 3},
    )
    assert r.status_code == 200
    body = r.json()["investors"]
    assert 1 <= len(body) <= 3
    assert all("FinTech" in i["domains"] for i in body)


def test_match_rejects_unknown_domain_and_stage(client):
    assert client.post("/match", json={"description": "x", "domain": "Security"}).status_code == 400
    assert client.post("/match", json={"description": "x", "stages": ["IPO"]}).status_code == 400
