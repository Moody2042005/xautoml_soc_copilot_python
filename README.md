# XAutoML SOC Copilot — Python Edition

**A human-centered, explainable SOC workflow prototype built entirely with Python.** Flutter and Figma are not part of this edition. The analyst interface is a responsive Streamlit web application; local data is stored in SQLite by default, with PostgreSQL supported through `DATABASE_URL`.

## What is included

- **SOC Command Center:** campaign overview, risk queue, severity distribution.
- **Triage & Investigation:** filter incidents, inspect synthetic evidence, record analyst verdicts.
- **Explainable AI Inspector:** plain-language feature signal summary and bounded what-if sensitivity analysis.
- **Model Health:** production/shadow model comparison and demo lifecycle promotion.
- **Response Governance:** request, approve, or veto simulated response actions; no network change is executed.
- **Robustness Lab:** safe perturbation experiments on synthetic feature vectors only.
- **Research Studio:** consent capture, anonymized interviews, five moderated usability tasks, task metrics, and evidence-based summaries.
- **Audit Trail:** SHA-256 hash-chained records for important prototype decisions.

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # Windows; on macOS/Linux use: cp .env.example .env
python run.py
```

Open the local URL printed by Streamlit (normally `http://127.0.0.1:8501`).

SQLite is the default, so the demo works without PostgreSQL or Redis. To use PostgreSQL, set a suitable SQLAlchemy URL in `.env`, for example:
`DATABASE_URL=postgresql+psycopg://USER:PASSWORD@127.0.0.1:5433/xautoml_soc_copilot`

Never place a real password in source control. The password from any pasted prompt has intentionally not been copied into this project.

## Research integrity

The Research Studio is an instrument for collecting actual evidence; it does not manufacture participants or results. Recruit real participants, obtain consent, conduct the interview and usability tasks, and enter observations accurately. Report only recorded evidence. Use participant codes (P01, P02...), avoid names and confidential workplace details, and use synthetic incidents. The supplied research protocol and consent form are in `docs/research/`.

## Important limitations

This is an advanced academic/product prototype, not a production SOC platform. Demo risk scores and feature contributions are illustrative heuristics, not validated AutoML/SHAP/LIME results. Drift scores are seeded demonstration values, not live ADWIN/DDM telemetry. All response actions are simulated. Do not connect it to production infrastructure or use it to make operational security decisions without model validation, authentication/RBAC, tenant isolation, secure deployment, threat modelling, penetration testing, monitoring, and authorized integrations.

## AASTMT DHCS template mapping

See `docs/AASTMT_TEMPLATE_MAPPING.md` and `docs/HUMAN_CENTERED_DESIGN.md`. The app itself serves as the clickable interactive prototype; the research module supports real interviews and usability evaluation. The included low/high-fidelity concept images remain supporting design artefacts, not a Figma dependency.
