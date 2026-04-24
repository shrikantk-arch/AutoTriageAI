# Settings module
import streamlit as st
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

def render():
    st.title("⚙️ Settings and Policies")
    st.write("Configure system settings and policies here.")
    
    with st.expander("Model Settings"):
        severity_threshold = st.slider("Severity Threshold", 0.0, 1.0, 0.5)
        confidence_threshold = st.slider("Confidence Threshold", 0.0, 1.0, 0.7)
        
    with st.expander("Assignment Rules"):
        st.text_area("Assignment Policy Rules")
        if st.button("Save Settings"):
            st.success("Settings saved!")
