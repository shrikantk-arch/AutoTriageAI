import streamlit as st
import requests

API_BASE = "http://localhost:8000"

def render():
    st.title("👥 Assignment")
    short_desc = st.text_input("Short description", "KYC verification degraded in production")
    required_skills = st.text_input("Required skills (comma-separated)", "KYC, Python, APIs")
    severity = st.selectbox("Final Severity", ["P1","P2","P3","P4"], index=1)
    domain = st.text_input("Domain", "Customer Onboarding")

    if st.button("Get Top Candidates"):
        payload = {
            "short_description": short_desc,
            "description": "",
            "required_skills": required_skills,
            "domain": domain
        }
        # Call assign
        with st.spinner("Ranking engineers..."):
            r = requests.post(f"{API_BASE}/assign", json=payload)
            r.raise_for_status()
            data = r.json()
        st.subheader("Top Candidates")
        for i, c in enumerate(data['candidates'], start=1):
            st.write(f"{i}. {c['name']} (score {c['score']}) – Skills: {c['skills']} – Oncall: {c['is_oncall']}")
