# Assignment module
import streamlit as st
import requests
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

API_BASE = "http://localhost:8000"

def render():
    st.title("👥 Assignment")
    
    with st.form("assignment_form"):
        short_description = st.text_input("Short Description *", placeholder="Brief summary of the issue")
        description = st.text_area("Description", placeholder="Detailed description")
        category = st.text_input("Category", placeholder="e.g., Hardware, Software, Network")
        subcategory = st.text_input("Subcategory", placeholder="e.g., Printer, Database, WiFi")
        cmdb_ci = st.text_input("CMDB CI", placeholder="Configuration item")
        impact = st.selectbox("Impact", ["Low", "Medium", "High", "Critical"])
        urgency = st.selectbox("Urgency", ["Low", "Medium", "High", "Critical"])
        domain = st.text_input("Domain", value="Customer Onboarding")
        required_skills = st.text_input("Required Skills", placeholder="e.g., Python, Database")
        final_severity = st.selectbox("Final Severity", ["P1", "P2", "P3", "P4"])
        
        if st.form_submit_button("Get Assignment"):
            if not short_description:
                st.error("Short Description is required!")
            else:
                with st.spinner("Assigning..."):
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
                            "required_skills": required_skills,
                            "final_severity": final_severity
                        }
                        resp = requests.post(f"{API_BASE}/assign", json=payload)
                        
                        if resp.status_code == 200:
                            result = resp.json()
                            st.success("Assignment Complete!")
                            st.subheader("Assigned Engineers")
                            candidates = result.get("candidates", [])
                            for i, candidate in enumerate(candidates, 1):
                                st.write(f"{i}. {candidate}")
                        else:
                            st.error(f"API Error {resp.status_code}: {resp.text}")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")

