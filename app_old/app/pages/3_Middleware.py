import streamlit as st

st.set_page_config(page_title="Middleware — Old", page_icon="🌪️")
st.title("3. Middleware — Old Way")

st.warning(
    "**Problem:** No server-level middleware. Cross-cutting concerns (auth, logging, "
    "rate limiting) must be copy-pasted into every page."
)

st.subheader("The boilerplate you copy into every page")
st.code(
    '''# page_a.py
def check_auth():
    if "token" not in st.query_params:
        st.error("🔒 Unauthorized")
        st.stop()

check_auth()   # ← copy this into EVERY page
st.title("Page A")
...

# page_b.py
def check_auth():                     # ← duplicated
    if "token" not in st.query_params:
        st.error("🔒 Unauthorized")
        st.stop()

check_auth()
st.title("Page B")
...''',
    language="python",
)

st.error("Forget to add `check_auth()` to one page → security hole. No central enforcement.")

st.subheader("Live demo: per-page auth guard")
token = st.query_params.get("token", "")
if not token:
    st.error("🔒 This page is 'protected' — but only because we copy-pasted the guard here.")
    st.markdown("Add `?token=demo` to the URL to proceed.")
    st.stop()

st.success(f"✅ Token accepted: `{token}` — but this guard lives only in this file.")
st.markdown("If someone adds a new page and forgets the guard, it's unprotected.")
