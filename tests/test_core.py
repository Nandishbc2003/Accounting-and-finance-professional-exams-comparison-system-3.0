import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.scoring import weighted_score, rank_courses, inverse_normalize
from core.eligibility import check_eligibility
from core.validation import validate_courses
from services.catalogue import load_courses, filter_courses, search_courses
from services.fees import fee_estimate, convert
from services.planner import study_plan, make_ics

def test_catalogue_valid():
    cs = load_courses()
    assert len(cs) == 10
    assert validate_courses(cs) == []

def test_search_alias():
    cs = load_courses()
    assert any(c["id"] == "ca-india" for c in search_courses(cs, "chartered accountant"))
    assert any(c["id"] == "us-cpa" for c in search_courses(cs, "CPA"))

def test_filter_budget_and_role():
    out = filter_courses(load_courses(), role="Auditor", max_budget=300000)
    assert out and all("Auditor" in c["roles"] for c in out)

def test_weighted_score_missing_and_zero():
    score, coverage, _ = weighted_score({"a": 1.0, "b": None}, {"a": 1, "b": 1})
    assert score == 1.0 and coverage == 0.5
    assert weighted_score({"a": 1.0}, {"a": 0})[0] is None
    assert inverse_normalize(None, 0, 10) is None

def test_ranking_sorted():
    ranked = rank_courses(load_courses(), {"budget":3,"time":3,"role":3,"geography":2,"flexibility":2},
                          "Auditor", True, 600000)
    scores = [r["score"] for r in ranked]
    assert scores == sorted(scores, reverse=True)

def test_eligibility():
    cs = {c["id"]: c for c in load_courses()}
    assert check_eligibility(cs["us-cma"], "School (Class 12 or equivalent)")["status"].startswith("Not eligible")
    assert check_eligibility(cs["us-cma"], "Bachelor degree", "Commerce")["status"] == "Potentially eligible"

def test_fees_and_convert():
    c = load_courses()[0]
    lines, total = fee_estimate(c, attempts=2, years=3, tuition_per_year=10000, tax_percent=10)
    assert total > sum(v for _, v, _ in lines[:-1])
    assert convert(8500, 85) == 100
    assert convert(100, 0) is None

def test_planner():
    c = load_courses()[0]
    plan = study_plan(c, hours_per_week=10, break_weeks=2)
    assert plan["calendar_weeks"] == plan["study_weeks"] + 2
    assert "BEGIN:VCALENDAR" in make_ics(plan, c["abbr"])
