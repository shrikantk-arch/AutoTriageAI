import streamlit as st

def render():
    st.title("⚙️ Settings & Policies")
    st.write("Manage policy keywords, thresholds, and prompts (stub for POC).")
    st.text_area("P1 Keywords", "production outage, system down, cannot login, trading halted, data loss, security breach")
    st.text_area("P2 Keywords", "degraded, latency, intermittent, partial outage, payment delays")
    st.checkbox("Force lower severity for non-prod markers (uat, sit, dev, test)", value=True)
    st.info("For production, wire these to a policy store and database.")
