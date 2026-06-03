import streamlit as st

st.set_page_config(page_title="FastAPI Mount — Old", page_icon="🌪️")
st.title("4. FastAPI Mounting — Old Way")

st.error(
    "**Not possible with Tornado.** "
    "You cannot mount a FastAPI (or any ASGI) sub-application inside a Tornado server. "
    "They use completely different concurrency models."
)

st.markdown("""
**What mounting FastAPI would give you:**
- Full REST API with Pydantic validation
- Auto-generated Swagger UI at `/api/docs`
- OpenAPI spec at `/api/openapi.json`
- All served from the **same port** as your Streamlit UI
""")

st.subheader("The workaround")
st.code(
    """# Separate process #1 — Streamlit
streamlit run app.py --server.port 8501

# Separate process #2 — FastAPI
uvicorn api:fastapi_app --port 8000

# Nginx config to proxy both behind /app and /api
location /app { proxy_pass http://localhost:8501; }
location /api { proxy_pass http://localhost:8000; }
""",
    language="bash",
)
st.caption("3 services. A reverse proxy. CORS headers. All for one demo app.")
