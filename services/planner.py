import math
from datetime import date, timedelta

def study_plan(course, hours_per_week=10, break_weeks=4, repeat_factor=1.0, start=None):
    if hours_per_week <= 0:
        raise ValueError("hours_per_week must be positive")
    total_hours = course["study_hours"] * repeat_factor
    study_weeks = math.ceil(total_hours / hours_per_week)
    calendar_weeks = study_weeks + break_weeks
    start = start or date.today()
    end = start + timedelta(weeks=calendar_weeks)
    levels = course.get("levels", [])
    milestones = []
    if levels:
        per = max(1, study_weeks // len(levels))
        for i, lev in enumerate(levels):
            milestones.append(dict(stage=lev, target_week=min(study_weeks, per * (i + 1)),
                                   target_date=str(start + timedelta(weeks=min(calendar_weeks, per * (i + 1))))))
    return dict(total_hours=round(total_hours), study_weeks=study_weeks,
                calendar_weeks=calendar_weeks, start=str(start), estimated_end=str(end),
                milestones=milestones,
                note="Range depends on exam windows, attempts, eligibility and practical experience; not a guaranteed completion date.")

def make_ics(plan, title):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Nexus NeuroMorphSim//EN"]
    for i, m in enumerate(plan["milestones"]):
        d = m["target_date"].replace("-", "")
        lines += ["BEGIN:VEVENT", f"UID:nexus-{i}-{d}@local", f"DTSTART;VALUE=DATE:{d}",
                  f"SUMMARY:{title} - {m['stage']}", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines)
