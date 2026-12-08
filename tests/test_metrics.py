from dashboard.metrics import abs_change, cagr, first_from, latest, ranking

ROWS = [
    {"economy": "IT", "country_iso3": "ITA", "year": 2000, "value": 100.0},
    {"economy": "IT", "country_iso3": "ITA", "year": 2001, "value": 110.0},
    {"economy": "IT", "country_iso3": "ITA", "year": 2010, "value": 200.0},
]


def test_latest():
    assert latest(ROWS)["value"] == 200.0


def test_first_from_exact_and_after():
    assert first_from(ROWS, 2000)["year"] == 2000
    assert first_from(ROWS, 2002)["year"] == 2010  # gap: takes next available


def test_cagr():
    # 100 -> 200 over 10 years
    assert abs(cagr(ROWS, 2000) - (2 ** 0.1 - 1)) < 1e-9


def test_cagr_impossible():
    assert cagr([{"year": 2000, "value": 5.0}], 2000) is None
    zero = [{"year": 2000, "value": 0.0}, {"year": 2001, "value": 3.0}]
    assert cagr(zero, 2000) is None


def test_abs_change():
    assert abs_change(ROWS, 2000) == 100.0


def test_ranking_descending():
    other = [{"year": 2020, "value": 50.0}]
    r = ranking({"ITA": ROWS, "ESP": other})
    assert r[0] == ("ITA", 200.0) and r[1] == ("ESP", 50.0)
