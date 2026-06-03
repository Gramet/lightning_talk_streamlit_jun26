import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="WebSocket — New", page_icon="⚡")
st.title("5. Real-Time Streaming — New Way")

st.success(
    "A custom WebSocket endpoint at `/ws/counter` pushes data to the browser. "
    "No polling, no `st.rerun()`, no script re-runs."
)

st.subheader("Live demo: server-pushed counter via WebSocket")
components.html(
    """
    <div style="font-family: monospace; font-size: 2rem; padding: 1rem;
                background: #0e1117; color: #00ff88; border-radius: 8px;
                text-align: center;">
        <div id="counter">Connecting...</div>
        <div style="font-size: 0.9rem; color: #888; margin-top: 0.5rem;">
            Server-pushed via WebSocket — no st.rerun()
        </div>
    </div>
    <script>
        const ws = new WebSocket("ws://localhost:8502/ws/counter");
        ws.onmessage = (e) => {
            document.getElementById("counter").textContent = "Count: " + e.data;
        };
        ws.onerror = () => {
            document.getElementById("counter").textContent = "WebSocket error — is app running?";
        };
    </script>
    """,
    height=120,
)

st.divider()
st.subheader("The WebSocket code (in main.py)")
st.code(
    '''from starlette.routing import WebSocketRoute
from starlette.websockets import WebSocket
import asyncio

async def ws_counter(websocket: WebSocket):
    await websocket.accept()
    count = 0
    while True:
        await websocket.send_text(str(count))  # push to browser
        count += 1
        await asyncio.sleep(1)

app = App("home.py", routes=[
    WebSocketRoute("/ws/counter", ws_counter),
])

# Browser-side (in st.html()):
# const ws = new WebSocket("ws://localhost:8502/ws/counter");
# ws.onmessage = (e) => updateUI(e.data);''',
    language="python",
)
st.caption("The Streamlit page doesn't re-run. The JS handles the update. Zero Python overhead per tick.")
