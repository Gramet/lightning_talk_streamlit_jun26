import requests
import streamlit as st

st.set_page_config(page_title="Background Tasks — New", page_icon="⚡")
st.title("6. Background Tasks — New Way")

st.success(
    "Starlette's `BackgroundTask` runs after the response is sent. "
    "The HTTP response returns **immediately** — the work happens asynchronously."
)

st.subheader("Live demo: trigger a 3-second task, get instant response")
if st.button("⚡ Submit (non-blocking)"):
    try:
        resp = requests.post("http://localhost:8502/trigger-task", timeout=3)
        data = resp.json()
        st.success(
            f"Response received instantly! Task `{data['task_id']}` is running in the background."
        )
        st.json(data)
        st.markdown("Check the server logs — you'll see the task complete ~3s later.")
    except Exception as e:
        st.error(f"Request failed: {e}")

st.divider()
st.subheader("The background task code (in main.py)")
st.code(
    '''from starlette.background import BackgroundTask
from starlette.responses import JSONResponse

async def _heavy_work(task_id: str):
    await asyncio.sleep(3)          # e.g. send email, write to DB
    logger.info("Task %s done", task_id)

async def trigger_task(request):
    task_id = str(uuid.uuid4())[:8]
    task = BackgroundTask(_heavy_work, task_id)
    # Response goes to the client NOW; _heavy_work runs AFTER
    return JSONResponse({"status": "accepted", "task_id": task_id}, background=task)''',
    language="python",
)
st.caption(
    "The response is sent before `_heavy_work` executes. "
    "In the old Tornado app, the page would freeze for 3 seconds."
)
