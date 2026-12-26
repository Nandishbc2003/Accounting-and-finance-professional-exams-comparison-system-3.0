"""Nexus NeuroMorphSim - single documented launch entry point.
Run: streamlit run app.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st

st.set_page_config(page_title="Nexus NeuroMorphSim", page_icon="🧭", layout="wide",
                   initial_sidebar_state="auto")

from components import sections
from repositories import db

db.init_db()

PAGES = {
    "Overview": sections.render_overview,
    "Explore Courses": sections.render_explore,
    "Compare": sections.render_compare,
    "Recommendation Lab": sections.render_recommendation,
    "Career Paths": sections.render_careers,
    "Fees and Planning": sections.render_fees,
    "Syllabus Explorer": sections.render_syllabus,
    "Study Planner": sections.render_planner,
    "Saved Workspace": sections.render_saved,
    "Exams, Pass Rates and Jobs": sections.render_insights,
    "Data Sources": sections.render_sources,
    "Settings": sections.render_settings,
}

with st.sidebar:
    st.markdown("## 🧭 Nexus")
    st.caption("NeuroMorphSim")
    choice = st.radio("Navigate", list(PAGES), key="nav")
    st.caption("Bundled data dated 2026-12-26. Illustrative estimates: verify official sources.")
    if st.session_state.get("compare_ids"):
        st.write(f"Compare: {len(st.session_state['compare_ids'])} selected")

PAGES[choice]()
