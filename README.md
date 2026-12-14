---
title: Capstone Feasibility Prototype for CodeFounder AI
sdk: gradio
sdk_version: 5.50.0
app_file: app.py
pinned: false
---

# Capstone Feasibility Prototype for CodeFounder AI
A local AI-assisted restaurant front-desk feasibility prototype; original interface inspired by the *capabilities* of CodeFounder.ai. Public CLINC150 data, no paid APIs.

## Team
- **Tochukwu Adaobi Okafor**  — data, ML classifier, chat, Gradio app, experiment registry, report, checks; GitHub: **tochieche**
- **Maninder Singh Virdi**  — SQLite booking, validation, cancellation and CRM; GitHub: **add your username**
- **Ugochi Igwegbe**  — voice transcript and email/social drafts; GitHub: **Ugochiugee**

## Fresh setup
Install Conda (e.g. Miniconda), Python 3.12 and use:
```sh
conda env create -f environment.yml
conda activate frontdesk-capstone
python -m chat_agent.train
python -m chat_agent.fetch_data
python -m chat_agent.experiment
python -m ruff format --check .
python -m ruff check .
python -m pytest
python app.py
python dashboard.py
```
Or create a Python 3.12 venv and pip install requirements-dev.txt. For CPU-only Torch on Linux/Windows, install first with
`python -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu`, then install requirements-dev.
The selected registry release ships ready to run; training is optional for demo, required for reproduction. Model files are trusted local artifacts only.
Open http://127.0.0.1:7860. For the original website dashboard instead, run `python dashboard.py` and open http://127.0.0.1:8000.
Environment variables documented in .env.example can be exported in shell. The current version is specified in registry/current.txt.

## Demo
- Web assistant: "Please make me a restaurant reservation for two" → intent, confidence, next action. Empty input → error, not traceback.
- Enter a fictitious name, example.invalid email, future date, half-hour slot and party number; confirm, refresh list; cancel via reference.
- Voice transcript accepts typed caller message; dashboard adds browser speech recognition/synthesis where available; browser hardware varies.
- Generate and edit email/social drafts, confirm email consent, approve. Nothing sent. 
- Show reports/results.csv, final.json, worst_errors.csv, runs.jsonl, app_check.txt, registry metadata/card.

## Documentation
SCOPE.md, DATA.md, REPORT.md.
Local evidence: reports/pytest.txt, reports/app_check.txt and reports/http_smoke.txt.

## Submission links
**Video Recording:** https://humberital-my.sharepoint.com/:v:/r/personal/n10043871_humber_ca/_layouts/15/stream.aspx?id=%2Fpersonal%2Fn10043871_humber_ca%2FDocuments%2FGroup%204%20Capstone%20Documents%2FAUGC%205005%20Final%20Project%20Presentation%2FGroup%204%20-%20Capstone%20Feasibility%20Prototype%20for%20CodeFounder%20AI.mp4&share=cQoaPYp5kRQATJXBFnA34v4gEgUB8d2KHgLz9qT352zzt8UGTg&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0
**GitHub:** https://github.com/tochieche/Humber-AIGC5005_Final_Project 

## Limitations
No actual PSTN/social/SMTP, production authentication, payments, multilingual translation or real customer data. No real messages are sent.
