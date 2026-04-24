import streamlit as st
import pandas as pd
import requests

API_BASE = "http://localhost:8000"

def render():
    st.title("📥 Upload & Process (Excel POC)")
    file = st.file_uploader("Upload incidents (.xlsx)", type=["xlsx"])
    if st.button("Run Classification") and file:
        with st.spinner("Processing..."):
            files = {"file": file.getvalue()}
            # Streamlit provides bytes; requests expects tuple
            resp = requests.post(f"{API_BASE}/batch", files={"file": (file.name, file.getvalue(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")})
            resp.raise_for_status()
            data = resp.json()
            df = pd.DataFrame(data)
            st.success(f"Processed {len(df)} incidents")
            st.dataframe(df.head(50), use_container_width=True)
            st.download_button("Download Results", df.to_csv(index=False).encode('utf-8'), "annotated_incidents.csv", "text/csv")
    st.info("Use the sample at app/data/sample_incidents.xlsx if you don't have one.")
