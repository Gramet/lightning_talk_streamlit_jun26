import streamlit as st

st.set_page_config(page_title="MCP Server — New", page_icon="⚡")
st.title("7. MCP Server — New Way")

st.success(
    "An MCP server is mounted at `/mcp` in the same process. "
    "AI agents (Claude, Cursor, etc.) can call your ML model directly via the MCP protocol."
)

st.subheader("What's exposed via MCP")
st.markdown("""
| Tool | Description |
|------|-------------|
| `ml_predict` | Make a prediction using the pre-loaded RandomForest model |
| `get_model_info` | Return model type, n_estimators, n_features |
""")

st.subheader("MCP endpoint")
st.code("http://localhost:8502/mcp", language="text")
st.markdown(
    "Add this URL to your Claude Desktop / Cursor MCP config to use the tools above."
)

st.divider()
st.subheader("The MCP code (in main.py — ~10 lines)")
st.code(
    '''from mcp.server.fastmcp import FastMCP
from starlette.routing import Mount

mcp = FastMCP("Lightning Talk")

@mcp.tool()
def ml_predict(feature1: float, feature2: float,
               feature3: float, feature4: float) -> dict:
    """Make a prediction using the pre-loaded ML model."""
    pred = int(model_state.model.predict([[feature1, feature2, feature3, feature4]])[0])
    return {"prediction": pred}

app = App("home.py", routes=[
    Mount("/mcp", app=mcp.sse_app()),   # ← MCP server on same port
])''',
    language="python",
)
st.caption(
    "The MCP tools share in-process state with the Streamlit app — "
    "same loaded model, same DB connections, no serialization."
)
