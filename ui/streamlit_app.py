import streamlit as st
import sys
from pathlib import Path

# Add the parent directory to path so we can import app modules
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import page modules
from ui.pages import (
    upload_and_process_module,
    triage_module,
    assignment_module,
    settings_module,
    reports_module
)

st.set_page_config(page_title="Incident AI POC", layout="wide")

st.sidebar.title("Incident AI POC")
page = st.sidebar.radio("Navigate", (
    "Upload & Process", "Incident Triage", "Assignment", "Settings", "Reports"
))

if page == "Upload & Process":
    upload_and_process_module.render()
elif page == "Incident Triage":
    triage_module.render()
elif page == "Assignment":
    assignment_module.render()
elif page == "Settings":
    settings_module.render()
else:
    reports_module.render()
