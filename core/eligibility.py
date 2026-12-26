"""Preliminary eligibility guidance. Simplified rules, not an admission decision."""
EDUCATION_RANK = {
    "Class 10 or equivalent": 1,
    "School (Class 12 or equivalent)": 2,
    "Undergraduate (in progress)": 3,
    "Bachelor degree": 4,
    "Postgraduate degree": 5,
}
# course id: (minimum rank in this simplified rule, note to verify)
RULES = {
    "ca-india": (2, "Foundation route after Class 12; a direct entry route exists for some graduates."),
    "cma-india": (2, "Entry and direct-admission routes differ by stage."),
    "cs-india": (2, "CSEET route after Class 12; some graduates may be exempt from it."),
    "acca": (2, "Entry and exemptions depend on your prior qualifications."),
    "us-cma": (4, "A degree or approved certification and work experience are needed for certification; students may be able to sit exams earlier."),
    "us-cpa": (4, "Credit-hour, degree and experience rules differ by US state."),
    "cfa": (3, "Enrolment near graduation or with qualifying work experience may be possible."),
    "cia": (3, "Education and experience routes vary."),
    "cima": (2, "Certificate level is the usual starting point without prior qualifications."),
    "frm": (1, "No degree is assumed for the exams; certification needs work experience."),
}

def check_eligibility(course, education, discipline="", experience=0):
    rule = RULES.get(course.get("id"))
    if rule is None or education not in EDUCATION_RANK:
        return dict(status="Insufficient information", reasons=["No bundled rule for this input."],
                    missing=["Check the official awarding-body site"])
    minimum, note = rule
    missing = ["Current rules on the official site"]
    if minimum >= 3 and not discipline:
        missing.append("Degree discipline")
    if EDUCATION_RANK[education] < minimum:
        need = next(k for k, v in EDUCATION_RANK.items() if v == minimum)
        return dict(status="Not eligible yet (bundled minimum)",
                    reasons=[f"Simplified rule expects at least: {need}.", note], missing=missing)
    return dict(status="Potentially eligible",
                reasons=[note, f"Experience entered: {experience} year(s); it is not assessed here."],
                missing=missing)
