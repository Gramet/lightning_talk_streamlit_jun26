import time

import streamlit as st

st.set_page_config(page_title="Background Tasks — Old", page_icon="🌪️")
st.title("6. Background Tasks — Old Way")

st.warning(
    "**Problem:** Streamlit has no concept of background tasks. "
    "Any heavy work (sending email, writing to DB, running inference) "
    "blocks the script runner — the user sees a frozen spinner."
)

st.subheader("The problem in code")
st.code(
    '''if st.button("Submit"):
    with st.spinner("Working..."):
        time.sleep(3)       # ← heavy work — BLOCKS the entire UI
        send_notification()
    st.success("Done!")     # user waited 3s staring at a spinner''',
    language="python",
)

st.subheader("Live demo: click and watch the UI freeze")
if st.button("🔴 Submit (blocking)"):
    t0 = time.time()
    with st.spinner("Running heavy work... UI is frozen"):
        time.sleep(3)
    elapsed = round(time.time() - t0, 2)
    st.success(f"Done after {elapsed}s — user was blocked the whole time.")
    st.markdown("The button became unresponsive. The entire page was frozen.")
