import streamlit as st
import json
import os

from app.config import DECISIONS_LOG

def render():
    st.title("📊 Reports & Audit")
    if os.path.exists(DECISIONS_LOG):
        with open(DECISIONS_LOG) as f:
            lines = [json.loads(l) for l in f]
        st.write(f"Total decisions: {len(lines)}")
        st.json(lines[-10:])
    else:
        st.info("No decisions logged yet.")
