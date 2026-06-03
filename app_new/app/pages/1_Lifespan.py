import streamlit as st
from app import model_state

st.set_page_config(page_title="Lifespan — New", page_icon="⚡")
st.title("1. Lifespan Events — New Way")

st.success(
    "**The model was loaded BEFORE the first request**, via an ASGI lifespan startup hook. "
    "No user ever waits for a cold start."
)

if model_state.model is None:
    st.error("Model not in state — are you running with `uvicorn app.main:app`?")
    st.stop()

st.subheader("Live demo: instant prediction (model was ready at startup)")
cols = st.columns(4)
features = [
    cols[i].slider(f"Feature {i + 1}", 0.0, 1.0, 0.5, key=f"f{i}")
    for i in range(4)
]
pred = int(model_state.model.predict([features])[0])
proba = float(max(model_state.model.predict_proba([features])[0]))
st.metric("Prediction", pred)
st.metric("Confidence", f"{proba:.1%}")

st.divider()
st.subheader("The lifespan code (in main.py — runs once at startup)")
st.code(
    '''from contextlib import asynccontextmanager
from streamlit.starlette import App
from app import model_state

@asynccontextmanager
async def lifespan(app):
    # Runs BEFORE the server accepts any request
    model_state.model = train_model()
    print("✅ Model pre-loaded")
    yield
    # Runs at shutdown
    model_state.model = None

app = App("home.py", lifespan=lifespan)''',
    language="python",
)
st.caption(
    "The model lives in `model_state.py` (a plain module-level variable). "
    "All pages import it. Zero latency for any user."
)
