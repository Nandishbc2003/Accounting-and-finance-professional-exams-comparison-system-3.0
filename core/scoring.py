"""Transparent scoring.

total = sum(normalized_score_i * weight_i) / sum(active weights)
Missing criterion (None) is excluded and coverage is reported.
Higher normalized score is always better; cost/duration are inverted before scoring.
"""

def clamp01(x):
    return max(0.0, min(1.0, float(x)))

def inverse_normalize(value, low, high):
    """Lower raw value -> higher score. Returns None for missing value."""
    if value is None:
        return None
    if high == low:
        return 0.5
    return clamp01((high - value) / (high - low))

def weighted_score(scores, weights):
    """scores/weights: dict criterion->float|None / float. Returns (score|None, coverage, breakdown)."""
    active = {k: v for k, v in scores.items() if v is not None and weights.get(k, 0) > 0}
    total_weight = sum(weights.get(k, 0) for k in scores if weights.get(k, 0) > 0)
    if not active or sum(weights[k] for k in active) == 0:
        return None, 0.0, {}
    denom = sum(weights[k] for k in active)
    breakdown = {k: clamp01(v) * weights[k] / denom for k, v in active.items()}
    coverage = denom / total_weight if total_weight else 0.0
    return sum(breakdown.values()), coverage, breakdown

def rank_courses(courses, weights, target_role="", prefer_india=True, budget_inr=None):
    if not courses:
        return []
    costs = [(c["cost_inr_low"] + c["cost_inr_high"]) / 2 for c in courses]
    durs = [(c["duration_min"] + c["duration_max"]) / 2 for c in courses]
    out = []
    for c, cost, dur in zip(courses, costs, durs):
        role = 1.0 if target_role and target_role in c.get("roles", []) else (0.35 if target_role else 0.6)
        geo = 1.0 if (prefer_india and c["jurisdiction"] == "India") else (0.65 if prefer_india else 0.85)
        budget_fit = clamp01(1.2 - cost / budget_inr) if budget_inr else inverse_normalize(cost, min(costs), max(costs))
        scores = {
            "budget": budget_fit,
            "time": inverse_normalize(dur, min(durs), max(durs)),
            "role": role,
            "geography": geo,
            "flexibility": clamp01(len(c.get("modes", [])) / 3),
        }
        score, coverage, breakdown = weighted_score(scores, weights)
        reasons = []
        if target_role and target_role in c.get("roles", []):
            reasons.append(f"Listed as relevant to {target_role}")
        if prefer_india and c["jurisdiction"] == "India":
            reasons.append("India jurisdiction")
        if budget_inr and cost <= budget_inr:
            reasons.append("Illustrative mid-cost within stated budget")
        if not reasons:
            reasons.append("Ranked by your selected weights")
        out.append(dict(course=c, score=score, coverage=coverage, scores=scores,
                        breakdown=breakdown, reasons=reasons))
    # None scores last; stable tie-break by name
    return sorted(out, key=lambda r: (-(r["score"] if r["score"] is not None else -1), r["course"]["name"]))
