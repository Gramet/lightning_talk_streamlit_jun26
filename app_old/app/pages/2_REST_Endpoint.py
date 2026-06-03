import streamlit as st

st.set_page_config(page_title="REST Endpoint — Old", page_icon="🌪️")
st.title("2. Custom REST Endpoints — Old Way")

st.error(
    "**Not possible with Tornado.** "
    "Streamlit's Tornado server does not expose a way to add custom HTTP routes. "
    "To expose a `/predict` JSON endpoint, you need a **separate process**."
)

st.subheader("The painful architecture")
st.code(
    """# You need TWO processes:

# Terminal 1 — Streamlit UI
streamlit run app.py --server.port 8501

# Terminal 2 — separate Flask/FastAPI API
uvicorn api:app --port 8000
""",
    language="bash",
)

st.markdown("""
**Problems with this approach:**
- Two services to deploy, monitor, and keep in sync
- CORS configuration required for browser requests
- Shared state (e.g. a loaded model) must be serialized/passed between processes
- Double the infra cost
""")

st.subheader("What you wish you could write")
st.code(
    '''# Wishful thinking — this does NOT work on Tornado:
@app.route("/predict")
async def predict(request):
    return JSONResponse({"prediction": model.predict(...)})''',
    language="python",
)
