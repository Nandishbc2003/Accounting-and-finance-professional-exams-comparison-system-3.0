import io, json
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

from components.ui import load_css, hero, metric_row, course_card, disclaimer
from services.catalogue import load_courses, load_roles, load_syllabus, load_sources, filter_courses
from services.fees import fee_estimate, convert
from services.planner import study_plan, make_ics
from core.scoring import rank_courses
from core.eligibility import check_eligibility, EDUCATION_RANK
from core.validation import validate_courses
from repositories import db

def courses():
    return load_courses()

def by_id(cid):
    return next((c for c in courses() if c["id"] == cid), None)

def init_state():
    db.init_db()
    st.session_state.setdefault("compare_ids", [])
    st.session_state.setdefault("selected_id", None)

def shell(title, subtitle):
    load_css(); init_state(); hero(title, subtitle); disclaimer()

def actions(c, key_prefix):
    a, b, d = st.columns(3)
    with a:
        if st.button("View profile", key=f"{key_prefix}-view-{c['id']}"):
            st.session_state["selected_id"] = c["id"]; db.mark_recent(c["id"]); st.rerun()
    with b:
        label = "Remove from compare" if c["id"] in st.session_state["compare_ids"] else "Add to compare"
        if st.button(label, key=f"{key_prefix}-cmp-{c['id']}"):
            ids = st.session_state["compare_ids"]
            if c["id"] in ids: ids.remove(c["id"])
            elif len(ids) < 4: ids.append(c["id"])
            else: st.warning("Compare holds up to 4 qualifications. Remove one first.")
            st.rerun()
    with d:
        if st.button("Save to workspace", key=f"{key_prefix}-save-{c['id']}"):
            db.save_course(c["id"]); st.success(f"Saved {c['abbr']}")

def profile(c):
    st.subheader(f"{c['abbr']} - {c['name']}")
    t1, t2, t3, t4 = st.tabs(["Overview", "Entry and exams", "Fees and time", "Recognition and source"])
    with t1:
        st.write(c["desc"])
        st.write(f"**Awarding body:** {c['body']}")
        st.write(f"**Jurisdiction:** {c['jurisdiction']}  |  **Category:** {c['category']}  |  **Credential type:** {c['credential']}")
        st.write("**Relevant roles (relevance, not legal authorisation):** " + ", ".join(c["roles"]))
        st.write("**Study modes:** " + ", ".join(c["modes"]))
    with t2:
        st.write(f"**Entry route (bundled summary):** {c['entry']}")
        st.write("**Levels / stages:** " + " -> ".join(c["levels"]))
        st.write(f"**Papers/sections (bundled count):** {c['papers']}")
        edu = st.selectbox("Your education", list(EDUCATION_RANK), key=f"edu-{c['id']}")
        disc = st.text_input("Degree discipline (optional)", key=f"disc-{c['id']}")
        exp = st.number_input("Relevant experience (years)", 0, 40, 0, key=f"exp-{c['id']}")
        if st.button("Check eligibility guidance", key=f"elig-{c['id']}"):
            r = check_eligibility(c, edu, disc, exp)
            st.info(r["status"])
            for x in r["reasons"]: st.write("- " + x)
            if r["missing"]: st.warning("Missing / verify: " + "; ".join(r["missing"]))
    with t3:
        st.write(f"**Indicative duration:** {c['duration_min']}-{c['duration_max']} years")
        st.write(f"**Estimated study hours (illustrative):** {c['study_hours']:,}")
        st.write(f"**Illustrative total cost range:** INR {c['cost_inr_low']:,} - {c['cost_inr_high']:,}")
        st.caption(c["data_status"] + ". This is not an official quote.")
    with t4:
        st.write(c["recognition"])
        st.write(f"**Last bundled verification date:** {c['verified_date']}")
        st.link_button("Official awarding-body site", c["url"])
    actions(c, "profile")

def render_overview():
    shell("Accounting and Finance Professional Exams Comparison System",
          "Explore qualifications, compare alternatives, estimate cost and study time, and save a shortlist. India-first, with international pathways and explicit uncertainty.")
    cs = courses()
    metric_row([(len(cs), "Qualifications in catalogue"),
                (len(set(c['body'] for c in cs)), "Awarding bodies"),
                (len(set(c['jurisdiction'] for c in cs)), "Jurisdictions"),
                (len(load_sources()), "Official source links")])
    st.caption("Data freshness: bundled reference data dated 2026-12-26. Numeric fees/durations are illustrative estimates, not live data.")
    st.subheader("Quick start")
    q1, q2, q3 = st.columns(3)
    q1.info("New student: use Explore Courses, filter by role and budget, then open a profile.")
    q2.info("Qualified professional: use Recommendation Lab with a target role and time budget.")
    q3.info("Comparing options: add 2 to 4 courses to Compare from any card.")
    df = pd.DataFrame(cs)
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(px.bar(df.groupby("category").size().reset_index(name="count"),
                               x="category", y="count", title="Catalogue by category (catalogue only, not labour market)"),
                        width="stretch")
    with c2:
        st.plotly_chart(px.bar(df.groupby("jurisdiction").size().reset_index(name="count"),
                               x="jurisdiction", y="count", title="Catalogue by jurisdiction"),
                        width="stretch")
    st.subheader("Featured qualifications")
    for c in cs[:4]:
        course_card(c); actions(c, "feat")
    recent = [by_id(i) for i in db.list_recent()]
    recent = [c for c in recent if c]
    if recent:
        st.subheader("Recently viewed")
        for c in recent: st.write(f"- {c['abbr']} - {c['name']}")
    if st.session_state.get("selected_id"):
        sel = by_id(st.session_state["selected_id"])
        if sel: profile(sel)

def render_explore():
    shell("Explore Courses", "Search aliases such as CA, CPA or chartered accountant. Filters combine deterministically; unknown values are never treated as zero.")
    cs = courses()
    query = st.text_input("Search", placeholder="CA, ACCA, audit, risk...")
    c1, c2, c3 = st.columns(3)
    cats = c1.multiselect("Category", sorted(set(c['category'] for c in cs)))
    juris = c2.multiselect("Jurisdiction", sorted(set(c['jurisdiction'] for c in cs)))
    bodies = c3.multiselect("Awarding body", sorted(set(c['body'] for c in cs)))
    c4, c5, c6 = st.columns(3)
    role = c4.selectbox("Target role", [""] + [r["name"] for r in load_roles()])
    mode = c5.selectbox("Study mode", ["", "Self study", "Online", "Coaching", "Tuition provider"])
    budget = c6.number_input("Max illustrative budget (INR, 0 = no limit)", 0, 5000000, 0, step=50000)
    view = st.radio("View", ["Grid", "List"], horizontal=True)
    if st.button("Reset filters"):
        st.rerun()
    out = filter_courses(cs, query, cats, juris, bodies, role, budget or None, mode)
    st.write(f"**{len(out)} matching qualification(s)**")
    if not out:
        st.warning("No matches. Clear a filter or broaden the search; a course may be excluded by category, jurisdiction, role, mode or budget.")
    if view == "List":
        for c in out:
            course_card(c); actions(c, "list")
    else:
        cols = st.columns(2)
        for i, c in enumerate(out):
            with cols[i % 2]:
                course_card(c); actions(c, "grid")
    if st.session_state.get("selected_id"):
        sel = by_id(st.session_state["selected_id"])
        if sel:
            st.divider(); profile(sel)

def render_compare():
    shell("Compare", "Select 2 to 4 qualifications. Differences are highlighted without declaring a universal winner.")
    cs = courses()
    names = {c["abbr"]: c["id"] for c in cs}
    chosen = st.multiselect("Qualifications", list(names),
                            default=[c["abbr"] for c in cs if c["id"] in st.session_state["compare_ids"]],
                            max_selections=4)
    st.session_state["compare_ids"] = [names[x] for x in chosen]
    sel = [by_id(i) for i in st.session_state["compare_ids"]]
    sel = [c for c in sel if c]
    if len(sel) < 2:
        st.info("Add at least two qualifications from Explore, or select them above.")
        return
    rows = []
    fields = [("Awarding body","body"),("Jurisdiction","jurisdiction"),("Category","category"),
              ("Credential type","credential"),("Entry route","entry"),("Levels","levels"),
              ("Duration (years)","duration"),("Illustrative cost (INR)","cost"),
              ("Study hours (illustrative)","study_hours"),("Papers/sections","papers"),
              ("Study modes","modes"),("Relevant roles","roles"),("Recognition note","recognition"),
              ("Data status","data_status"),("Official site","url")]
    for label, key in fields:
        row = {"Attribute": label}
        for c in sel:
            if key == "levels": v = " -> ".join(c["levels"])
            elif key == "duration": v = f"{c['duration_min']}-{c['duration_max']}"
            elif key == "cost": v = f"{c['cost_inr_low']:,} - {c['cost_inr_high']:,}"
            elif key in ("modes","roles"): v = ", ".join(c[key])
            else: v = c.get(key, "Not available")
            row[c["abbr"]] = str(v)
        rows.append(row)
    df = pd.DataFrame(rows)
    st.dataframe(df, width="stretch", hide_index=True)
    st.download_button("Download comparison CSV", df.to_csv(index=False), "nexus-comparison.csv", "text/csv")
    chart = pd.DataFrame([dict(course=c["abbr"], mid_cost=(c["cost_inr_low"]+c["cost_inr_high"])/2,
                               study_hours=c["study_hours"]) for c in sel])
    a, b = st.columns(2)
    with a:
        st.plotly_chart(px.bar(chart, x="course", y="mid_cost", title="Illustrative mid-cost (INR)"), width="stretch")
    with b:
        st.plotly_chart(px.bar(chart, x="course", y="study_hours", title="Illustrative study hours"), width="stretch")
    st.caption("Charts use bundled illustrative estimates in INR. Do not compare unlike currencies without a dated conversion rate.")

def render_recommendation():
    shell("Recommendation Lab / Best Fit", "Explainable ranking from your weights. Guidance only: no qualification guarantees a job, salary or licence.")
    preset = st.selectbox("Preset", ["Balanced", "Lowest cost", "Audit career", "Investment career", "Flexible study"])
    presets = {"Balanced":(3,3,3,2,2), "Lowest cost":(5,2,2,2,1), "Audit career":(2,2,5,3,1),
               "Investment career":(2,2,5,1,2), "Flexible study":(2,3,2,1,5)}
    pb, pt, pr, pg, pf = presets[preset]
    c1, c2, c3 = st.columns(3)
    edu = c1.selectbox("Education", list(EDUCATION_RANK))
    role = c2.selectbox("Target role", [r["name"] for r in load_roles()],
                        index=1 if preset=="Audit career" else (4 if preset=="Investment career" else 0))
    budget = c3.number_input("Budget (INR)", 50000, 3000000, 600000, step=50000)
    c4, c5 = st.columns(2)
    hours = c4.slider("Study hours per week", 2, 40, 12)
    prefer_india = c5.checkbox("Prefer India jurisdiction", True)
    st.subheader("Weights (0 disables a criterion)")
    wcols = st.columns(5)
    weights = {
        "budget": wcols[0].slider("Budget", 0, 5, pb),
        "time": wcols[1].slider("Time", 0, 5, pt),
        "role": wcols[2].slider("Role fit", 0, 5, pr),
        "geography": wcols[3].slider("Geography", 0, 5, pg),
        "flexibility": wcols[4].slider("Flexibility", 0, 5, pf),
    }
    st.caption("Formula: total = sum(normalized score x weight) / sum(active weights). Missing criteria are excluded and coverage is shown. Eligibility is checked separately.")
    ranked = rank_courses(courses(), weights, role, prefer_india, budget)
    for r in ranked[:6]:
        c = r["course"]
        elig = check_eligibility(c, edu)
        score_txt = "Not available" if r["score"] is None else f"{r['score']:.2f} / 1.00"
        st.markdown(f"### {c['abbr']} - score {score_txt} (coverage {r['coverage']:.0%})")
        st.write("Reasons: " + "; ".join(r["reasons"]))
        st.write(f"Trade-offs: illustrative cost INR {c['cost_inr_low']:,}-{c['cost_inr_high']:,}; "
                 f"duration {c['duration_min']}-{c['duration_max']} years; at {hours} hrs/week study effort is about "
                 f"{c['study_hours']/hours:.0f} study weeks before breaks/exam windows.")
        st.write(f"Eligibility guidance: **{elig['status']}**. Next step: verify entry and exemptions on the official site.")
        st.progress(r["score"] or 0)
        actions(c, "rec")
    st.subheader("Sensitivity check")
    alt = dict(weights); alt["budget"] = min(5, alt["budget"] + 1)
    alt_ranked = rank_courses(courses(), alt, role, prefer_india, budget)
    st.write("If budget weight rises by 1, top 3 become: " + ", ".join(r["course"]["abbr"] for r in alt_ranked[:3]))
    st.write("Current top 3: " + ", ".join(r["course"]["abbr"] for r in ranked[:3]))

def render_careers():
    shell("Career Paths", "Role relevance is not legal authorisation. Licensing and signing rights are jurisdiction-specific.")
    roles = load_roles(); cs = courses()
    role_name = st.selectbox("Target role", [r["name"] for r in roles])
    role = next(r for r in roles if r["name"] == role_name)
    st.write(role["description"])
    st.write("**Typical skills:** " + ", ".join(role["skills"]))
    st.subheader("Qualifications listing relevance to this role")
    rel = [c for c in cs if role_name in c["roles"]]
    if not rel: st.info("No bundled qualification lists this role.")
    for c in rel:
        course_card(c); actions(c, "career")
    st.subheader("Skills matrix (bundled relevance)")
    skill_names = sorted(set(s for r in roles for s in r["skills"]))
    rows = []
    for c in cs:
        row = {"Qualification": c["abbr"]}
        for s in skill_names:
            row[s] = "Relevant" if any(s in r["skills"] and r["name"] in c["roles"] for r in roles) else "-"
        rows.append(row)
    st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)
    st.caption("Demand and salary: Not available in bundled data. No live job counts or salary promises are shown; verify with dated, geography-specific labour sources before deciding.")

def render_fees():
    shell("Fees and Planning", "Separate illustrative base amounts from user-entered tuition, materials, travel and tax. Never treat this as an official quote.")
    cs = courses()
    abbr = st.selectbox("Qualification", [c["abbr"] for c in cs])
    c = next(x for x in cs if x["abbr"] == abbr)
    a, b, d = st.columns(3)
    attempts = a.number_input("Attempts (overall factor)", 1, 5, 1)
    years = b.number_input("Study years", 1, 10, 3)
    tax = d.number_input("Tax % (user-entered)", 0.0, 40.0, 0.0)
    e, f, g, h = st.columns(4)
    tuition = e.number_input("Tuition per year (INR)", 0, 1000000, 0, step=5000)
    subs = f.number_input("Annual subscription (INR)", 0, 500000, 0, step=1000)
    materials = g.number_input("Materials total (INR)", 0, 500000, 0, step=1000)
    travel = h.number_input("Travel total (INR)", 0, 500000, 0, step=1000)
    lines, total = fee_estimate(c, attempts, years, tuition, materials, travel, tax, subs)
    df = pd.DataFrame(lines, columns=["Line item", "INR", "Type"])
    st.dataframe(df, width="stretch", hide_index=True)
    st.metric("Estimated total (INR)", f"{total:,.0f}")
    rate = st.number_input("Optional conversion: INR per 1 USD (dated/user rate, 0 = none)", 0.0, 500.0, 0.0)
    if rate:
        st.write(f"Converted at your entered rate: USD {convert(total, rate):,.0f}. Record the rate date in your notes; historical estimates are not silently updated.")
    st.download_button("Download fee estimate CSV", df.to_csv(index=False), "nexus-fee-estimate.csv", "text/csv")
    st.link_button("Verify current official fees", c["url"])

def render_syllabus():
    shell("Syllabus Explorer", "Concise original topic summaries with official links. Full copyrighted syllabi are not copied.")
    data = load_syllabus()
    q = st.text_input("Search topics", placeholder="tax, audit, ethics, risk...")
    course_filter = st.selectbox("Qualification", ["All"] + sorted(set(x["course"] for x in data)))
    out = [x for x in data if (course_filter == "All" or x["course"] == course_filter)
           and (not q or q.lower() in (x["topic"] + x["paper"] + x["summary"]).lower())]
    st.write(f"**{len(out)} topic record(s)**")
    st.dataframe(pd.DataFrame(out), width="stretch", hide_index=True)
    st.subheader("Compare topic coverage")
    picks = st.multiselect("Qualifications to compare", sorted(set(x["course"] for x in data)), max_selections=4)
    if picks:
        topics = sorted(set(x["topic"] for x in data if x["course"] in picks))
        rows = []
        for t in topics:
            row = {"Topic": t}
            for p in picks:
                row[p] = "Covered in bundled summary" if any(x["course"] == p and x["topic"] == t for x in data) else "Not in bundled summary"
            rows.append(row)
        st.dataframe(pd.DataFrame(rows), width="stretch", hide_index=True)

def render_planner():
    shell("Study Planner", "Study effort is separated from calendar duration, exam windows and practical experience.")
    cs = courses()
    abbr = st.selectbox("Qualification", [c["abbr"] for c in cs])
    c = next(x for x in cs if x["abbr"] == abbr)
    a, b, d = st.columns(3)
    hours = a.slider("Hours per week", 2, 40, 12)
    breaks = b.number_input("Planned break weeks", 0, 52, 4)
    repeat = d.slider("Repeat / revision factor", 1.0, 2.0, 1.15, step=0.05)
    plan = study_plan(c, hours, int(breaks), repeat)
    metric_row([(f"{plan['total_hours']:,}", "Total study hours (adjusted)"),
                (plan["study_weeks"], "Study weeks"),
                (plan["calendar_weeks"], "Calendar weeks incl. breaks"),
                (plan["estimated_end"], "Illustrative end date")])
    st.caption(plan["note"])
    st.dataframe(pd.DataFrame(plan["milestones"]), width="stretch", hide_index=True)
    st.download_button("Download plan CSV", pd.DataFrame(plan["milestones"]).to_csv(index=False),
                       "nexus-study-plan.csv", "text/csv")
    st.download_button("Download calendar (.ics)", make_ics(plan, c["abbr"]),
                       "nexus-study-plan.ics", "text/calendar")

def render_saved():
    shell("Saved Workspace", "Saved locally in SQLite on this machine. Export before moving devices.")
    saved = [by_id(i) for i in db.list_saved()]
    saved = [c for c in saved if c]
    if not saved:
        st.info("Nothing saved yet. Use Save to workspace on any course card.")
        return
    for c in saved:
        course_card(c)
        if st.button(f"Remove {c['abbr']}", key=f"rm-{c['id']}"):
            db.remove_saved(c["id"]); st.rerun()
    df = pd.DataFrame([{k: c[k] for k in ["abbr","name","body","jurisdiction","category","url"]} for c in saved])
    st.download_button("Export shortlist CSV", df.to_csv(index=False), "nexus-shortlist.csv", "text/csv")
    st.download_button("Export workspace JSON", json.dumps([c["id"] for c in saved], indent=2),
                       "nexus-workspace.json", "application/json")

def render_sources():
    shell("Data Sources", "Official awarding-body links are bundled; numeric estimates are illustrative and must be re-verified.")
    st.dataframe(pd.DataFrame(load_sources()), width="stretch", hide_index=True)
    errors = validate_courses(courses())
    if errors:
        st.error("Catalogue validation issues: " + "; ".join(errors))
    else:
        st.success(f"Catalogue validation passed for {len(courses())} records (required fields and ranges).")
    st.write("**Not available in bundled data:** live fees, pass rates, job-posting counts and salary ranges. "
             "These require dated official or labour-market sources with geography and methodology, so the app shows them as unavailable rather than inventing values.")
    st.write("**Exemptions:** recorded only as official-route summaries. This tool does not infer exemptions; check the awarding body's exemption checker.")
    st.write("**Recognition:** qualification, membership, public practice rights and statutory signing authority are different things and vary by jurisdiction.")

def render_settings():
    shell("Settings", "Local preferences and data controls. No API keys or internet access are required for bundled data.")
    st.write("Theme is configured in `.streamlit/config.toml`. Reduced-motion preferences are respected in CSS.")
    if st.button("Clear saved workspace and recently viewed"):
        db.clear_all(); st.success("Local workspace cleared.")
    st.download_button("Download catalogue JSON", json.dumps(courses(), indent=2),
                       "nexus-catalogue.json", "application/json")
    st.caption("JavaScript note: essential interactions use native Streamlit widgets, so the app works without custom components. "
               "Decorative animation is CSS-only with a reduced-motion fallback.")

def render_insights():
    shell("Exams, Pass Rates and Jobs", "A dated snapshot with sources. It does not update itself; check the link before relying on a figure.")
    data = json.loads((Path(__file__).resolve().parents[1] / "data" / "insights.json").read_text(encoding="utf-8"))
    st.caption("Collected from web search on 2026-12-26. India pay and demand figures are not included.")
    for area in dict.fromkeys(x["area"] for x in data):
        st.subheader(area)
        df = pd.DataFrame([x for x in data if x["area"] == area])[["qualification","item","value","source","source_type","url"]]
        st.dataframe(df, width="stretch", hide_index=True, column_config={"qualification": "Qualification", "item": "Item", "value": "Figure", "source": "Source", "source_type": "Source type", "url": st.column_config.LinkColumn("Link", display_text="Open")})
