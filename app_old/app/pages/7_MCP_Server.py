import streamlit as st

st.set_page_config(page_title="MCP Server — Old", page_icon="🌪️")
st.title("7. MCP Server — Old Way")

st.error(
    "**Not possible with Tornado.** "
    "An MCP (Model Context Protocol) server requires an HTTP transport layer "
    "that can be mounted alongside your app. Tornado's closed routing makes this impossible."
)

st.markdown("""
**What MCP enables:**
- Expose your Streamlit app's data and ML models as **tools** for AI agents (Claude, Cursor, etc.)
- Any MCP-compatible client can call your model's `predict()` function directly
- One URL serves both humans (Streamlit UI) and AI agents (MCP endpoint)
""")

st.subheader("What you'd need without ASGI")
st.code(
    """# Option A: Run a completely separate MCP server process
python mcp_server.py  # separate port, separate process

# Option B: Use a serverless function (Lambda, Cloud Run)
# — disconnect between your model state and the MCP server

# Neither option can share in-process state with your Streamlit app.
""",
    language="bash",
)

st.caption("With Starlette, you mount the MCP server on the same app in 3 lines of code.")
