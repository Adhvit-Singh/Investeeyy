import pytest

from investeeyy import DOMAINS


def test_predict_returns_top_k_sorted(matcher):
    preds = matcher.predict_domains("solar panels batteries and energy storage", k=3)
    assert len(preds) == 3
    sims = [p.similarity for p in preds]
    assert sims == sorted(sims, reverse=True)
    assert preds[0].domain == "EnergyTech"


def test_all_domains_scored(matcher):
    assert {p.domain for p in matcher.domain_scores("anything at all")} == set(DOMAINS)


@pytest.mark.parametrize("pitch", ["", "   "])
def test_empty_pitch_rejected(matcher, pitch):
    with pytest.raises(ValueError):
        matcher.predict_domains(pitch)
    with pytest.raises(ValueError):
        matcher.match_investors(pitch)


def test_domain_filter_is_exact(matcher):
    for m in matcher.match_investors("phishing detection", domain="Cybersecurity", top_k=50):
        assert "Cybersecurity" in m.investor.domains


def test_unknown_domain_raises(matcher):
    with pytest.raises(ValueError):
        matcher.match_investors("a pitch", domain="Security")


def test_stage_filter(matcher):
    results = matcher.match_investors("a startup", stages=["Series B"], top_k=50)
    assert results
    assert all("Series B" in m.investor.stages for m in results)


def test_investor_who_backed_the_same_idea_ranks_first(matcher, investors):
    inv = investors[10]
    company = inv.portfolio[0]
    best = matcher.match_investors(company.description, top_k=60)
    top_ids = [m.investor.id for m in best if m.closest_company == company.name]
    assert best[0].closest_company == company.name
    assert inv.id in top_ids


def test_scores_sorted_and_limited(matcher):
    results = matcher.match_investors("online shopping marketplace", top_k=5)
    assert len(results) == 5
    scores = [m.score for m in results]
    assert scores == sorted(scores, reverse=True)
