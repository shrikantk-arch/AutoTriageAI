# Incident Severity & Assignment – Excel POC (FastAPI + Streamlit)

This repository contains a Python-first, end-to-end **POC scaffold** to:

- **Classify incident severity (P1–P4)** using a hybrid approach: LLM rationale + calibrated ML confidence.
- **Assign incidents** to best-fit engineers using a skill-based scoring engine.
- Provide **UI (Streamlit)** for batch processing via **Excel** and triage/override.
- Include a **ServiceNow connector template** for production integration.

> Domain sample: **Customer Onboarding application for a Stocks Trading platform.**

---

## Quick Start

### 1) Setup
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # update keys if you plan to call Azure OpenAI / ServiceNow
```

### 2) Train the (stub) classifier
```bash
python scripts/train_classifier.py  # trains a calibrated Logistic Regression on TF-IDF embeddings
```

### 3) Run APIs and UI
```bash
# Terminal 1 – FastAPI
uvicorn app.main:app --reload --port 8000

# Terminal 2 – Streamlit UI
streamlit run ui/streamlit_app.py
```

### 4) Try the Excel POC
- Open Streamlit UI → **Upload & Process** → upload `app/data/sample_incidents.xlsx` → Run.
- Download annotated results with `llm_severity`, `confidence`, `final_severity`, `assignee`.

---

## Project Structure
```
incident-ai-poc/
  app/
    data/
      sample_incidents.xlsx
      engineers.csv
      models/  # trained artifacts (.joblib)
    models/
      embedder.py
      classifier.py
      policy.py
      llm_client.py
    services/
      assignment.py
      servicenow_client.py
      explainability.py
    main.py
    config.py
    utils.py
  ui/
    streamlit_app.py
    pages/
      1_📥_Upload_and_Process.py
      2_🧭_Incident_Triage.py
      3_👥_Assignment.py
      4_⚙️_Settings_and_Policies.py
      5_📊_Reports_and_Audit.py
  scripts/
    train_classifier.py
  requirements.txt
  .env.example
  README.md
```

---

## Notes
- The **LLM client** is a safe **mock** by default (keyword/rule-based). If you provide Azure OpenAI credentials in `.env`, you can switch to live calls.
- The **embedding** step is implemented with **TF‑IDF** for offline POC. Replace with Azure embeddings for production.
- The **ServiceNow client** is a template with methods and payloads; wire it to your instance when ready.
- All decisions are logged to `app/data/decisions.jsonl` for audit.

---

## Security
Do not upload real PII or confidential data. For production, enable PII masking, AAD auth, and host Azure OpenAI in-region.
