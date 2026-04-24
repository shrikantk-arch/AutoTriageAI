# Triage module
import streamlit as st
import requests
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

API_BASE = "http://localhost:8000"

def render():
    st.title("🧭 Incident Triage")
    
    # Create form for incident details
    with st.form("incident_form"):
        short_description = st.text_input("Short Description *", placeholder="Brief summary of the issue")
        description = st.text_area("Description", placeholder="Detailed description")
        category = st.text_input("Category", placeholder="e.g., Hardware, Software, Network")
        subcategory = st.text_input("Subcategory", placeholder="e.g., Printer, Database, WiFi")
        cmdb_ci = st.text_input("CMDB CI", placeholder="Configuration item")
        impact = st.selectbox("Impact", ["Low", "Medium", "High", "Critical"])
        urgency = st.selectbox("Urgency", ["Low", "Medium", "High", "Critical"])
        domain = st.text_input("Domain", value="Customer Onboarding")
        required_skills = st.text_input("Required Skills", placeholder="e.g., Python, Database")
        
        if st.form_submit_button("Classify Incident"):
            if not short_description:
                st.error("Short Description is required!")
            else:
                with st.spinner("Classifying..."):
                    try:
                        payload = {
                            "short_description": short_description,
                            "description": description,
                            "category": category,
                            "subcategory": subcategory,
                            "cmdb_ci": cmdb_ci,
                            "impact": impact,
                            "urgency": urgency,
                            "domain": domain,
                            "required_skills": required_skills
                        }
                        resp = requests.post(f"{API_BASE}/classify", json=payload)
                        
                        if resp.status_code == 200:
                            result = resp.json()
                            st.success("Classification Complete!")
                            
                            col1, col2 = st.columns(2)
                            with col1:
                                st.metric("LLM Severity", result.get("llm_severity", "N/A"))
                                st.metric("Final Severity", result.get("final_severity", "N/A"))
                            with col2:
                                st.metric("Confidence", f"{result.get('confidence', 0):.2%}")
                            
                            st.subheader("Rationale")
                            st.write(result.get("rationale", "N/A"))
                            
                            st.subheader("Evidence Terms")
                            st.write(", ".join(result.get("evidence_terms", [])) or "None")
                            
                            st.subheader("Policy Flags")
                            flags = result.get("policy_flags", {})
                            for flag, value in flags.items():
                                st.write(f"- {flag}: {value}")
                        else:
                            st.error(f"API Error {resp.status_code}: {resp.text}")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")

