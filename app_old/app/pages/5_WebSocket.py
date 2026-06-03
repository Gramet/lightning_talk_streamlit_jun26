import time

import streamlit as st

st.set_page_config(page_title="WebSocket — Old", page_icon="🌪️")
st.title("5. Real-Time Streaming — Old Way")

st.warning(
    "**Problem:** No custom WebSocket endpoints. Real-time data must be simulated "
    "using a `while True` polling loop with `st.rerun()`. "
    "This re-runs the entire Streamlit script on every tick."
)

st.subheader("The polling workaround")
st.code(
    '''import time, streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0

st.metric("Counter", st.session_state.count)
time.sleep(1)              # ← blocks the script runner
st.session_state.count += 1
st.rerun()                 # ← re-runs the ENTIRE script''',
    language="python",
)

st.markdown("""
**Problems:**
- Every tick re-runs the entire page (expensive, flickers)
- `time.sleep()` blocks the Streamlit thread
- No real server push — it's just rapid refresh
- Impossible to receive data from an external source without polling an API
""")

st.subheader("Live demo: polling counter (watch the flicker)")
run = st.toggle("Run polling counter")

if run:
    counter_placeholder = st.empty()
    if "poll_count" not in st.session_state:
        st.session_state.poll_count = 0
    counter_placeholder.metric("Counter (polling)", st.session_state.poll_count)
    time.sleep(1)
    st.session_state.poll_count += 1
    st.rerun()
