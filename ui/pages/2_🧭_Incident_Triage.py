import streamlit as st
import requests

API_BASE = "http://localhost:8000"

def render():
    st.title("🧭 Incident Triage")
    short_desc = st.text_input("Short description", "Production onboarding service down")
    desc = st.text_area("Description", "All new account creations failing for all users. Error 503 from onboarding API.")
    category = st.text_input("Category", "Customer Onboarding")
    subcategory = st.text_input("Subcategory", "Account Creation")
    cmdb_ci = st.text_input("Configuration Item", "onboarding-service-prod")
    impact = st.selectbox("Impact", ["High","Medium","Low",""], index=0)
    urgency = st.selectbox("Urgency", ["High","Medium","Low",""], index=0)
    required_skills = st.text_input("Required skills (comma-separated)", "KYC, APIs, Kubernetes")

    if st.button("Classify Severity"):
        payload = {
            "short_description": short_desc,
            "description": desc,
            "category": category,
            "subcategory": subcategory,
            "cmdb_ci": cmdb_ci,
            "impact": impact,
            "urgency": urgency,
            "required_skills": required_skills
        }
        with st.spinner("Calling API..."):
            r = requests.post(f"{API_BASE}/classify", json=payload)
            r.raise_for_status()
            result = r.json()
        st.subheader(f"Severity: {result['final_severity']} (confidence {result['confidence']})")
        st.write("Rationale:", result['rationale'])
        st.write("Evidence:", ", ".join(result['evidence_terms']))
        st.write("Policy flags:", result['policy_flags'])
