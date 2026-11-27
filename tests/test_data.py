import json

import pytest

from investeeyy import DOMAINS
from investeeyy.data import DEFAULT_PATH, DataError, load_investors


def test_loads_sixty_fictional_investors(investors):
    assert len(investors) == 60
    assert all(i.email.endswith(".example") for i in investors)


def test_every_domain_has_investors(investors):
    covered = {d for i in investors for d in i.domains}
    assert covered == set(DOMAINS)


def test_no_personal_profile_links_in_dataset():
    text = DEFAULT_PATH.read_text(encoding="utf-8").lower()
    assert "linkedin" not in text
    assert "http" not in text


def test_unknown_domain_is_rejected(tmp_path):
    raw = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
    raw["investors"][0]["domains"] = ["Security"]
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(DataError):
        load_investors(bad)


def test_generator_output_is_committed(tmp_path, monkeypatch):
    """data/investors.json must equal what the generator produces."""
    import random
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import generate_investors as gen

    fresh = gen.build(random.Random(gen.SEED))
    committed = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))["investors"]
    assert fresh == committed
