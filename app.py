from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Vascular Registry", layout="wide")

st.iframe(Path(__file__).parent / "index.html", height=900)
