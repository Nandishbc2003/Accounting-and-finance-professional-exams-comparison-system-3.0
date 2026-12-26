REQUIRED = ["id","name","abbr","body","jurisdiction","category","entry","levels",
            "duration_min","duration_max","study_hours","cost_inr_low","cost_inr_high",
            "roles","url","data_status"]
def validate_courses(courses):
    errors = []
    ids = set()
    for c in courses:
        for f in REQUIRED:
            if f not in c or c[f] in (None, "", []):
                errors.append(f"{c.get('id','?')}: missing {f}")
        if c.get("id") in ids:
            errors.append(f"duplicate id {c.get('id')}")
        ids.add(c.get("id"))
        if c.get("cost_inr_low", 0) > c.get("cost_inr_high", 0):
            errors.append(f"{c.get('id')}: cost range inverted")
    return errors
