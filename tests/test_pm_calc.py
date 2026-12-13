import csv
import json
import math
from pathlib import Path

import pytest

import pm_calc

FIXTURES = Path(__file__).parent / "fixtures"


def test_rice_known_values():
    ranked = pm_calc.score_rows("rice", pm_calc.load_rows(str(FIXTURES / "backlog.csv")))
    scores = {r["id"]: r["score"] for r in ranked}
    assert scores == {"A": 800.0, "B": 500.0, "C": 500.0, "D": 2000.0}
    assert [r["id"] for r in ranked] == ["D", "A", "B", "C"]


def test_rice_rejects_zero_effort():
    rows = [{"id": "X", "title": "t", "reach": "10", "impact": "1", "confidence": "1", "effort": "0"}]
    with pytest.raises(pm_calc.CalcError, match="effort must be greater than 0"):
        pm_calc.score_rows("rice", rows)


def test_ice_and_wsjf_known_values():
    rows = pm_calc.load_rows(str(FIXTURES / "backlog.csv"))
    ice_rows = [{**r, "confidence": "0.5"} for r in rows]
    ice = {r["id"]: r["score"] for r in pm_calc.score_rows("ice", ice_rows)}
    assert ice == {"A": 3.0, "B": 8.0, "C": 4.0, "D": 2.25}
    wsjf = pm_calc.score_rows("wsjf", rows)
    assert [(r["id"], r["score"]) for r in wsjf] == [("B", 4.3333), ("C", 2.625), ("A", 1.6), ("D", 1.5)]


def test_ab_size_matches_reference_fixture():
    with open(FIXTURES / "ab_reference.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            res = pm_calc.ab_size(float(row["baseline"]), float(row["mde"]),
                                  float(row["alpha"]), float(row["power"]))
            assert res["per_arm"] == int(row["per_arm"])
            assert res["total"] == 2 * int(row["per_arm"])


def test_ab_size_relative_lift():
    assert pm_calc.ab_size(0.10, 0.5, relative=True)["per_arm"] == 686


def test_saas_ltv_refused_when_churn_unknown():
    for churn in (None, 0.0):
        res = pm_calc.saas(arpa=100, margin=0.8, churn=churn, cac=1200)
        assert res["ltv"] is None and res["ltv_cac"] is None
        assert any("churn" in n for n in res["notes"])
    code, out = pm_calc.run(["saas", "--arpa", "100", "--margin", "80%", "--cac", "1200", "--json"])
    assert code == 0 and json.loads(out)["ltv"] is None


def test_saas_ltv_known_values():
    res = pm_calc.saas(arpa=100, margin=0.8, churn=0.02, cac=1200)
    assert res["ltv"] == 4000.0 and res["ltv_cac"] == 3.33


def test_saas_payback_months():
    assert pm_calc.saas(arpa=100, margin=0.8, churn=0.02, cac=1200)["payback_months"] == 15.0
    assert pm_calc.saas(arpa=100, margin=0.8, churn=None, cac=None)["payback_months"] is None


@pytest.mark.parametrize("raw,field,expected", [
    ("5%", "confidence", 0.05), ("0.05", "confidence", 0.05), (" 80 % ", "margin", 0.8),
    ("1,200", "reach", 1200.0), (3, "effort", 3.0), ("12.5%", "churn", 0.125),
])
def test_percent_and_decimal_parsing(raw, field, expected):
    assert math.isclose(pm_calc.parse_number(raw, field), expected)


@pytest.mark.parametrize("raw,field", [("80", "confidence"), ("abc", "reach"), ("", "effort"),
                                        ("-1", "reach"), ("nan", "impact"), (True, "reach")])
def test_bad_numbers_rejected(raw, field):
    with pytest.raises(ValueError):
        pm_calc.parse_number(raw, field)


def test_csv_in_markdown_table_out():
    code, out = pm_calc.run(["rice", str(FIXTURES / "backlog.csv")])
    assert code == 0
    lines = out.splitlines()
    assert lines[0] == "| Rank | ID | Title | Reach | Impact | Confidence | Effort | RICE |"
    assert [line.split("|")[2].strip() for line in lines[2:]] == ["D", "A", "B", "C"]
    assert "| 3 | B | Bulk export |" in lines[4]


def test_json_output_for_agents():
    code, out = pm_calc.run(["wsjf", str(FIXTURES / "backlog.csv"), "--json"])
    data = json.loads(out)
    assert code == 0 and data[0]["id"] == "B" and data[0]["rank"] == 1


def test_missing_fields_all_listed():
    code, out = pm_calc.run(["rice", str(FIXTURES / "missing_fields.csv")])
    assert code == 2
    assert "row 1 (id=A): missing impact, effort" in out
    assert "row 2 (id=B): missing reach" in out


def test_ab_size_errors_all_listed():
    code, out = pm_calc.run(["ab-size", "--baseline", "abc", "--mde", "-1"])
    assert code == 2 and "baseline" in out and "mde" in out
