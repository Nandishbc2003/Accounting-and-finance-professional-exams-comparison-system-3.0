import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"

def _load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))

def load_courses(): return _load("courses.json")
def load_roles(): return _load("roles.json")
def load_syllabus(): return _load("syllabus.json")
def load_sources(): return _load("sources.json")

def search_courses(courses, query):
    words = (query or "").lower().split()
    if not words:
        return list(courses)
    def text(c):
        parts = [c["name"], c["abbr"], c["body"], c["desc"], c["category"]] + c.get("aliases", []) + c.get("roles", [])
        return " ".join(parts).lower()
    return [c for c in courses if all(w in text(c) for w in words)]

def filter_courses(courses, query="", categories=None, jurisdictions=None, bodies=None,
                   role="", max_budget=None, mode=""):
    out = []
    for c in search_courses(courses, query):
        if categories and c["category"] not in categories: continue
        if jurisdictions and c["jurisdiction"] not in jurisdictions: continue
        if bodies and c["body"] not in bodies: continue
        if role and role not in c["roles"]: continue
        if mode and mode not in c["modes"]: continue
        # budget test uses the low end of the illustrative range
        if max_budget and c["cost_inr_low"] > max_budget: continue
        out.append(c)
    return out
