<div align="center">
 
![header](https://capsule-render.vercel.app/api?type=waving&color=0:0B1220,50:22D3EE,100:8B5CF6&height=200&section=header&text=Nexus%20NeuroMorphSim&fontSize=46&fontColor=ffffff&animation=fadeIn)
 
![typing](https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=22D3EE&center=true&vCenter=true&width=700&lines=Compare+Accounting+%26+Finance+Exams;CA+%7C+CMA+%7C+CS+%7C+ACCA+%7C+CPA+%7C+CFA;Plan+your+study.+Estimate+your+cost.;Choose+with+clear+reasons.)
 
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white) ![CSS](https://img.shields.io/badge/CSS-1572B6?style=for-the-badge&logo=css&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![License_MIT](https://img.shields.io/badge/License_MIT-22D3EE?style=for-the-badge&logo=opensourceinitiative&logoColor=white)
 
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Nandishbc2003/Accounting-and-finance-professional-exams-comparison-system-3.0)
 
</div>
 
---
 
## 📑 Contents
 
[About](#-about) · [Who it helps](#-who-it-helps) · [Qualifications](#-qualifications) · [40 features](#-40-features) · [Tech](#-built-with) · [How it works](#-how-it-works) · [Quick start](#-quick-start) · [Structure](#-project-structure) · [Data notes](#-data-notes) · [Roadmap](#-roadmap)
 
## 🌟 About
 
An **Accounting and Finance Professional Exams Comparison System**. Explore qualifications, compare them side by side, estimate cost and study time, and save your shortlist.
 
## 🎯 Who it helps
 
| 🎓 Students | 👔 Professionals | 🔄 Career changers |
|---|---|---|
| Find a first qualification | Add a specialisation | See entry routes and roles |
 
## 🏅 Qualifications
 
| Area | Courses |
|---|---|
| 📒 Accounting | CA India · ACCA · US CPA |
| 📊 Management accounting | CMA India · US CMA · CIMA/CGMA |
| 🏛️ Governance and audit | CS India · CIA |
| 📈 Investment and risk | CFA · FRM |
 
## ✨ 40 features
 
### 🏠 Dashboard
 
| # | Feature |
|---|---|
| 1 | ✅ Overview dashboard |
| 2 | ✅ Summary counters |
| 3 | ✅ Chart by category |
| 4 | ✅ Chart by jurisdiction |
| 5 | ✅ Featured qualifications |
| 6 | ✅ Recently viewed courses |
 
### 🔎 Discover
 
| # | Feature |
|---|---|
| 7 | ✅ 10 qualifications |
| 8 | ✅ Short-name search (CA, CPA) |
| 9 | ✅ Category filter |
| 10 | ✅ Jurisdiction filter |
| 11 | ✅ Awarding body filter |
| 12 | ✅ Target role filter |
| 13 | ✅ Study mode filter |
| 14 | ✅ Budget filter |
| 15 | ✅ Grid and list views |
| 16 | ✅ Course profiles with tabs |
| 17 | ✅ Official website links |
 
### ⚖️ Compare and decide
 
| # | Feature |
|---|---|
| 18 | ✅ Compare 2 to 4 courses |
| 19 | ✅ Cost and study-hour charts |
| 20 | ✅ Comparison CSV download |
| 21 | ✅ Basic eligibility check |
| 22 | ✅ Ranked recommendations |
| 23 | ✅ 5 ready-made presets |
| 24 | ✅ Adjustable weights |
| 25 | ✅ Reasons and data coverage |
| 26 | ✅ Budget sensitivity check |
 
### 💼 Careers and money
 
| # | Feature |
|---|---|
| 27 | ✅ 9 career roles |
| 28 | ✅ Skills table |
| 29 | ✅ Fee calculator |
| 30 | ✅ INR to USD at your rate |
| 31 | ✅ Fee CSV download |
 
### 📚 Study
 
| # | Feature |
|---|---|
| 32 | ✅ Syllabus topic search |
| 33 | ✅ Topic coverage comparison |
| 34 | ✅ Study planner |
| 35 | ✅ Calendar (.ics) download |
| 36 | ✅ Study plan CSV download |
 
### 💾 Workspace and data
 
| # | Feature |
|---|---|
| 37 | ✅ Saved shortlist |
| 38 | ✅ Shortlist export (CSV, JSON) |
| 39 | ✅ Exam, pass rate and pay snapshot |
| 40 | ✅ Data sources and validation |
 
## 🛠 Built with
 
| Language / tool | Used for |
|---|---|
| 🐍 Python | App logic, scoring, planner |
| 🎈 Streamlit | User interface |
| 🐼 pandas | Tables and CSV files |
| 📊 Plotly | Charts |
| 🗄️ SQLite | Saved shortlist |
| 🎨 HTML and CSS | Cards, theme, animation |
| 🧾 JSON | Course data |
| ⚙️ TOML | Theme settings |
| 🖥️ Shell and Batch | One-click launchers |
| 🐳 Docker | Container setup |
 
## 🧠 How it works
 
```mermaid
flowchart LR
    A[👤 You] --> B[🎈 Streamlit screens]
    B --> C[⚙️ Services and scoring]
    C --> D[(🧾 JSON data)]
    C --> E[(🗄️ SQLite shortlist)]
    C --> F[📊 Charts and downloads]
```
 
**Scoring:** `total = sum(score × weight) / sum(active weights)`, using budget, time, role, location and flexibility.
 
## 🚀 Quick start
 
**Codespaces or any terminal**
 
```bash
pip install -r requirements.txt
streamlit run app.py
```
 
**Windows:** double-click `run_windows.bat`  
**Mac or Linux:** `sh run_mac_linux.sh`  
**Docker:** `docker build -t nexus . && docker run -p 8501:8501 nexus`
 
**Tests:** `pip install pytest`, then `python -m pytest -q`
 
## 📂 Project structure
 
```text
📦 project
├── 🚀 app.py            start here
├── 🧩 components/       screens and cards
├── ⚙️ core/             scoring, eligibility, validation
├── 🔧 services/         catalogue, fees, planner
├── 🗄️ repositories/     SQLite storage
├── 🧾 data/             courses, roles, syllabus, sources
├── 🎨 assets/           styles and logo
└── 🧪 tests/            unit tests
```
 
## ⚠️ Data notes
 
> [!IMPORTANT]
> Fees, duration and study hours are **rough estimates**, and eligibility rules are **simplified**. Exam dates, pass rates and pay are a partial snapshot taken on **26 December 2026**, partly from news and trade sites. Check the official awarding body before deciding.
 
## 🗺 Roadmap
 
- [ ] 🧭 Step-by-step course finder
- [ ] 🔁 Exemptions explorer
- [ ] 📅 More exam dates and pass rates
- [ ] 💰 India salary data
- [ ] 🔐 User login
- [ ] ☀️ Light theme
 
## 🤝 Contributing
 
Found a wrong fee or date? Open an **Issue** with the official link.
 
## 📜 License
 
MIT. See [LICENSE](LICENSE).
 
<div align="center">
 
### ⭐ If this helped you, give the project a star! ⭐
 
![footer](https://capsule-render.vercel.app/api?type=waving&color=0:8B5CF6,100:22D3EE&height=110&section=footer)
 
</div>
 
