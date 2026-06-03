import requests
import streamlit as st

st.set_page_config(page_title="Middleware — New", page_icon="⚡")
st.title("3. Middleware — New Way")

st.success(
    "A single `RequestTimingMiddleware` wraps **every** request — pages, API routes, WebSocket handshakes. "
    "No per-page boilerplate."
)

st.subheader("Live demo: X-Process-Time-Ms header on every response")
if st.button("Check response headers for /predict"):
    try:
        resp = requests.post(
            "http://localhost:8502/predict",
            json={"features": [0.5, 0.5, 0.5, 0.5]},
            timeout=3,
        )
        timing = resp.headers.get("X-Process-Time-Ms", "not found")
        st.json(dict(resp.headers))
        st.success(f"X-Process-Time-Ms: **{timing}**ms — added by middleware, not the route handler")
    except Exception as e:
        st.error(f"Request failed: {e}")

st.divider()
st.subheader("The middleware code (in main.py — one definition, all routes covered)")
st.code(
    '''from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware import Middleware
import time

class RequestTimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        t0 = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.1f}"
        return response

app = App("home.py", middleware=[
    Middleware(RequestTimingMiddleware),   # ← applies to EVERYTHING
])''',
    language="python",
)
st.caption("Auth, rate limiting, CORS, logging — all centralised here instead of scattered across pages.")
