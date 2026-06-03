import streamlit as st

st.set_page_config(
    page_title="Streamlit + Starlette (New)",
    page_icon="⚡",
    layout="wide",
)

st.title("⚡ Streamlit with Starlette Backend (v1.57+)")
st.markdown(
    "This app uses the **new Starlette/ASGI backend**. "
    "Navigate the pages to see each new capability."
)
st.info("Run with: `uv run uvicorn app.main:app --port 8502`")
