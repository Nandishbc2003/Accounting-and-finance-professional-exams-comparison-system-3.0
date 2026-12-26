# Nexus NeuroMorphSim

**Accounting and Finance Professional Exams Comparison System**

A Streamlit decision-support app to explore qualifications (CA India, CMA India, CS India, ACCA, US CMA, US CPA, CFA, CIA, CIMA/CGMA, FRM), compare 2-4 options, check eligibility guidance, run an explainable Best Fit ranking, estimate fees, plan study time, explore syllabus topics and career roles, and save a local shortlist.

It is **not** an admissions authority, licensing body or financial adviser. Bundled fees, durations and study hours are **illustrative estimates** dated 2026-12-26, clearly labelled in the UI. Verify current fees, eligibility, exemptions and exam dates on the official awarding-body site linked for each course. A dated, sourced snapshot of some exam dates, pass rates and US pay is in data/insights.json; it does not update itself. Eligibility rules and fee ranges are simplified and not verified.

## Quick start

Install Python 3.11 or newer (internet is needed the first time).

- Windows: double-click `run_windows.bat`
- Mac/Linux: run `sh run_mac_linux.sh`

## Run manually

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

No API keys or internet access are needed for bundled data. Saved workspace and recently viewed are stored in local SQLite at `data/local.db` (created on first run, git-ignored).

## Deploy

- **Streamlit Community Cloud:** push this folder to GitHub, create an app with main file `app.py`. Note: local SQLite on ephemeral hosts may reset; use Export shortlist in Saved Workspace.
- **Docker:** `docker build -t nexus . && docker run -p 8501:8501 nexus`

## Tests

```bash
python -m pytest -q
# or without pytest installed, the test functions are plain asserts importable by any runner
```

## Project tree

```
app.py                  Single launch entry point + sidebar navigation
components/ui.py        CSS loading, hero, metrics, course cards (escaped HTML)
components/sections.py  All page renderers
core/scoring.py         Transparent weighted scoring + ranking
core/eligibility.py     Rule-based eligibility guidance
core/validation.py      Catalogue validation
core/models.py          Course dataclass
services/catalogue.py   JSON loading, search, deterministic filters
services/fees.py        Fee estimate + currency conversion
services/planner.py     Study plan + .ics export
repositories/db.py      SQLite saved/recent store
data/*.json             Bundled catalogue, roles, syllabus summaries, sources
assets/styles.css       Nexus navy/cyan/violet theme, reduced-motion support
assets/logo.svg         Original logo mark
tests/test_core.py      Unit tests
.streamlit/config.toml  Theme/server config
```

## Scoring methodology

`total = sum(normalized score x weight) / sum(active weights)`. Criteria: budget fit, time (shorter is better), role relevance, geography preference, study-mode flexibility. Missing criteria are excluded and coverage is displayed. Eligibility is assessed separately from preference score. Weights are user-adjustable; a sensitivity check shows the effect of raising budget weight.

## JavaScript / components note

Essential interactions use native Streamlit widgets (reliable across reruns, no fragile DOM selectors). Animation is CSS-only with `prefers-reduced-motion` support. No remote scripts, no eval, user text is escaped before HTML rendering, and `unsafe_allow_html` is restricted to trusted templates in `components/ui.py`.

## Data and sources

Official awarding-body homepages are bundled in `data/sources.json` with publisher and retrieval date. Syllabus entries are concise original summaries, not copied syllabi. To update data, edit `data/courses.json` (keep `data_status` honest), then run tests; validation checks required fields and cost ranges.

## License

MIT. Logo and styles are original to this project. No stock photos are bundled, so no photo attribution is required; the hero uses CSS gradients as the visual fallback by design.
