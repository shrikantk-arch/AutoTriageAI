# Upload and Process module
import streamlit as st
import pandas as pd
import requests
import sys
import tempfile
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

API_BASE = "http://localhost:8000"

def render():
    st.title("📥 Upload & Process")
    
    # Default sample file path
    sample_file_path = project_root / "app" / "data" / "sample_incidents.xlsx"
    
    # Load sample incidents by default
    try:
        df = pd.read_excel(sample_file_path, engine='openpyxl')
        st.success(f"✅ Loaded {len(df)} sample incidents from sample_incidents.xlsx")
    except Exception as e:
        st.error(f"Error loading sample file: {e}")
        df = None
    
    # Option to upload a different file
    st.subheader("Or Upload Your Own File")
    uploaded_file = st.file_uploader("Upload incidents (.xlsx)", type=["xlsx"])
    if uploaded_file:
        try:
            df = pd.read_excel(uploaded_file, engine='openpyxl')
            st.success(f"✅ Loaded {len(df)} incidents from uploaded file")
        except Exception as e:
            st.error(f"Error loading file: {e}")
            df = None
    
    # Display incidents and process
    if df is not None:
        st.subheader(f"Incidents Preview ({len(df)} total)")
        st.dataframe(df.head(10), use_container_width=True)
        
        if st.button("🚀 Run Classification on All Incidents"):
            with st.spinner("Processing all incidents..."):
                try:
                    # Create temporary file in system temp directory
                    with tempfile.NamedTemporaryFile(suffix='.xlsx', delete=False) as tmp:
                        temp_file = tmp.name
                    
                    # Write dataframe to temp file
                    df.to_excel(temp_file, index=False, engine='openpyxl')
                    
                    # Send to API
                    with open(temp_file, 'rb') as f:
                        files = {"file": ("incidents.xlsx", f, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
                        resp = requests.post(f"{API_BASE}/batch", files=files)
                    
                    # Clean up temp file
                    os.remove(temp_file)
                    
                    if resp.status_code == 200:
                        result_data = resp.json()
                        result_df = pd.DataFrame(result_data)
                        
                        st.success(f"✅ Successfully processed {len(result_df)} incidents!")
                        
                        # Display results
                        st.subheader("Classification Results")
                        st.dataframe(result_df, use_container_width=True)
                        
                        # Download option
                        csv_data = result_df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            label="📥 Download Results as CSV",
                            data=csv_data,
                            file_name="classified_incidents.csv",
                            mime="text/csv"
                        )
                        
                        # Statistics
                        st.subheader("Classification Statistics")
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            p1_count = (result_df['final_severity'] == 'P1').sum()
                            st.metric("P1 (Critical)", p1_count)
                        with col2:
                            p2_count = (result_df['final_severity'] == 'P2').sum()
                            st.metric("P2 (High)", p2_count)
                        with col3:
                            p3_count = (result_df['final_severity'] == 'P3').sum()
                            st.metric("P3 (Medium)", p3_count)
                        with col4:
                            p4_count = (result_df['final_severity'] == 'P4').sum()
                            st.metric("P4 (Low)", p4_count)
                    else:
                        st.error(f"API Error {resp.status_code}: {resp.text}")
                except Exception as e:
                    st.error(f"Error processing incidents: {str(e)}")


