# Reports module
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

def render():
    st.title("📊 Reports and Audit")
    st.write("View audit logs and generate reports.")
    
    with st.expander("Audit Logs"):
        # Create sample audit data
        audit_data = {
            "Timestamp": ["2024-01-23 10:00", "2024-01-23 10:05", "2024-01-23 10:10"],
            "Action": ["Classification", "Assignment", "Classification"],
            "Status": ["Success", "Success", "Failed"],
            "User": ["System", "System", "System"]
        }
        df = pd.DataFrame(audit_data)
        st.dataframe(df, use_container_width=True)
