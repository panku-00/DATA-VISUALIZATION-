import pandas as pd
import streamlit as st

@st.cache_data
def load_data(uploaded_file):
    """Loads and caches the uploaded CSV file for performance."""
    try:
        # Read the file into a Pandas DataFrame
        df = pd.read_csv(uploaded_file)
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None