import streamlit as st

st.set_page_config(page_title="FastAPI Mount — New", page_icon="⚡")
st.title("4. FastAPI Mounting — New Way")

st.success(
    "A full FastAPI sub-application is mounted at `/api` — including Swagger UI. "
    "Same process, same port as the Streamlit UI."
)

st.subheader("Swagger UI — live at /api/docs")
st.markdown(
    "Open **[http://localhost:8502/api/docs](http://localhost:8502/api/docs)** "
    "in a new tab to see the auto-generated API documentation."
)
st.link_button("🔗 Open Swagger UI", "http://localhost:8502/api/docs")
st.info("The Swagger UI is served from the **same process and port** as this Streamlit page.")

st.divider()
st.subheader("The mount code (in main.py — 3 lines)")
st.code(
    '''from fastapi import FastAPI
from starlette.routing import Mount
from streamlit.starlette import App

api = FastAPI(title="Lightning Talk API", version="1.0")

@api.get("/status")
async def api_status():
    return {"status": "ok"}

@api.post("/predict")
async def api_predict(body: dict):
    return {"prediction": model.predict(body["features"])}

app = App("home.py", routes=[
    Mount("/api", app=api),   # ← Swagger UI auto-appears at /api/docs
])''',
    language="python",
)
