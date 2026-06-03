import requests
import streamlit as st

st.set_page_config(page_title="REST Endpoint — New", page_icon="⚡")
st.title("2. Custom REST Endpoints — New Way")

st.success(
    "A `/predict` JSON endpoint is defined **inline** in `main.py` alongside the Streamlit app. "
    "One process, one port, one deployment."
)

st.subheader("Live demo: call /predict from the page")
cols = st.columns(4)
features = [
    cols[i].slider(f"Feature {i + 1}", 0.0, 1.0, 0.5, key=f"f{i}")
    for i in range(4)
]

if st.button("POST /predict"):
    try:
        resp = requests.post(
            "http://localhost:8502/predict",
            json={"features": features},
            timeout=3,
        )
        data = resp.json()
        st.json(data)
        st.success(f"Prediction: **{data['prediction']}** (confidence: {data['confidence']:.1%})")
    except Exception as e:
        st.error(f"Request failed: {e}")

st.divider()
st.subheader("The route code (in main.py)")
st.code(
    '''from starlette.routing import Route
from starlette.responses import JSONResponse
from streamlit.starlette import App

async def predict(request):
    body = await request.json()
    features = body.get("features", [0.5]*4)
    pred = int(model_state.model.predict([features])[0])
    return JSONResponse({"prediction": pred, "confidence": ...})

app = App("home.py", routes=[
    Route("/predict", predict, methods=["POST"]),
])''',
    language="python",
)
