import streamlit as st

st.set_page_config(
    page_title="Streamlit + Tornado (Old)",
    page_icon="🌪️",
    layout="wide",
)

st.title("🌪️ Streamlit with Tornado Backend (v1.44)")
st.markdown(
    "This app uses the **old Tornado-based backend**. "
    "Navigate the pages to see each limitation."
)
st.info("Run with: `uv run streamlit run app/main.py`")
