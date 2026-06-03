import time

import numpy as np
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Lifespan — Old", page_icon="🌪️")
st.title("1. Lifespan Events — Old Way")

st.warning(
    "**Problem:** There are no startup hooks. The model loads on the **first user visit**, "
    "not before the server starts. Every cold start (restart, redeploy, new worker) "
    "forces the first user to wait."
)

st.subheader("Demo: @st.cache_resource cold start")
st.markdown(
    "Click **Reset** in the sidebar to clear the cache and simulate a cold start, "
    "then reload this page."
)

with st.sidebar:
    if st.button("🔄 Reset cache (simulate cold start)"):
        st.cache_resource.clear()
        st.rerun()


@st.cache_resource
def load_model():
    t0 = time.time()
    time.sleep(2)  # simulates slow model loading (e.g. loading weights from disk)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    rng = np.random.default_rng(42)
    clf.fit(rng.random((200, 4)), rng.integers(0, 2, 200))
    return clf, round(time.time() - t0, 2)


t_start = time.time()
with st.spinner("Loading model... (first user waits)"):
    model, load_time = load_model()
wall_time = round(time.time() - t_start, 2)

if wall_time > 0.1:
    st.error(f"⏱ Cold start: model loaded in **{load_time}s** — first user waited!")
else:
    st.success(f"⚡ Warm cache hit: model ready in **{wall_time}s** (already cached)")

st.divider()
st.subheader("The workaround code")
st.code(
    '''@st.cache_resource          # caches after first call
def load_model():
    time.sleep(2)               # ← first user always pays this cost
    clf = RandomForestClassifier(...)
    clf.fit(X, y)
    return clf

model = load_model()            # runs on first page visit, not at server start''',
    language="python",
)
st.caption("Subsequent visits are fast, but the **first user** after any restart always waits.")
