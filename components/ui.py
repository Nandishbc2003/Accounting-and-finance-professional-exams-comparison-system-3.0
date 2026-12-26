import html
from pathlib import Path
import streamlit as st
ROOT = Path(__file__).resolve().parents[1]

def load_css():
    p = ROOT / "assets" / "styles.css"
    if p.exists():
        st.markdown(f"<style>{p.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def hero(title, subtitle):
    st.markdown(
        f'<div class="nexus-hero"><span class="nexus-badge">NEXUS NEUROMORPHSIM</span>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></div>',
        unsafe_allow_html=True)

def metric_row(items):
    cols = st.columns(len(items))
    for col, (value, label) in zip(cols, items):
        with col:
            st.markdown(f'<div class="nexus-metric"><b>{html.escape(str(value))}</b>'
                        f'<span>{html.escape(label)}</span></div>', unsafe_allow_html=True)

def course_card(c):
    st.markdown(
        f'<div class="nexus-card"><h3>{html.escape(c["abbr"])} - {html.escape(c["name"])}</h3>'
        f'<div class="nexus-muted">{html.escape(c["body"])} | {html.escape(c["jurisdiction"])} | {html.escape(c["category"])}</div>'
        f'<p>{html.escape(c["desc"])}</p>'
        f'<div class="nexus-muted">Indicative duration {c["duration_min"]}-{c["duration_max"]} years | '
        f'Illustrative cost INR {c["cost_inr_low"]:,} - {c["cost_inr_high"]:,} | {html.escape(c["data_status"])}</div></div>',
        unsafe_allow_html=True)

def disclaimer():
    st.caption("Decision support only, not admissions, licensing or financial advice. "
               "Bundled numeric values are illustrative estimates; verify fees, eligibility and dates on the official awarding-body site.")
