from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Palay • Agusan del Sur", layout="wide")
dashboard = Path(__file__).with_name("Palay_Verified.html")
components.html(dashboard.read_text(encoding="utf-8"), height=850, scrolling=True)
