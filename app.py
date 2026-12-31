from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Viaje familiar de Año Nuevo", page_icon="🚙", layout="wide")
st.markdown(
    "<style>.block-container{padding:0;max-width:100%}header,footer{display:none}</style>",
    unsafe_allow_html=True,
)
st.iframe(Path(__file__).parent / "index.html")
