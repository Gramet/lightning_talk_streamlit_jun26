import asyncio
import uuid
import time
import logging
from contextlib import asynccontextmanager
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestClassifier

from starlette.background import BackgroundTask
from starlette.middleware import Middleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from starlette.routing import Mount, Route, WebSocketRoute
from starlette.websockets import WebSocket, WebSocketDisconnect
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP
from streamlit.starlette import App

from app import model_state

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# 1. Lifespan: pre-load model before first request
# ---------------------------------------------------------------------------
@asynccontextmanager
async def lifespan(app):
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    rng = np.random.default_rng(42)
    X = rng.random((200, 4))
    y = rng.integers(0, 2, 200)
    clf.fit(X, y)
    model_state.model = clf
    logger.info("✅ Model pre-loaded via lifespan startup")
    yield
    model_state.model = None
    logger.info("🛑 Model released via lifespan shutdown")


# ---------------------------------------------------------------------------
# 2. Custom REST endpoint: /predict
# ---------------------------------------------------------------------------
async def predict(request):
    body = await request.json()
    features = body.get("features", [0.5, 0.5, 0.5, 0.5])
    if model_state.model is None:
        return JSONResponse({"error": "model not loaded"}, status_code=503)
    pred = int(model_state.model.predict([features])[0])
    proba = float(max(model_state.model.predict_proba([features])[0]))
    return JSONResponse({"prediction": pred, "confidence": round(proba, 3)})


# ---------------------------------------------------------------------------
# 3. Middleware: request timing on every response
# ---------------------------------------------------------------------------
class RequestTimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        t0 = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        response.headers["X-Process-Time-Ms"] = f"{elapsed_ms:.1f}"
        logger.info("%s %s → %d (%.1fms)", request.method, request.url.path, response.status_code, elapsed_ms)
        return response


# ---------------------------------------------------------------------------
# 4. FastAPI sub-app mounted at /api
# ---------------------------------------------------------------------------
api = FastAPI(title="Lightning Talk API", version="1.0", docs_url="/docs")

@api.get("/status")
async def api_status():
    return {"status": "ok", "model_loaded": model_state.model is not None}

@api.post("/predict")
async def api_predict(body: dict):
    features = body.get("features", [0.5, 0.5, 0.5, 0.5])
    if model_state.model is None:
        return JSONResponse({"error": "model not loaded"}, status_code=503)
    pred = int(model_state.model.predict([features])[0])
    return {"prediction": pred}


# ---------------------------------------------------------------------------
# 5. WebSocket: push a counter every second
# ---------------------------------------------------------------------------
async def ws_counter(websocket: WebSocket):
    await websocket.accept()
    count = 0
    try:
        while True:
            await websocket.send_text(str(count))
            count += 1
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        pass


# ---------------------------------------------------------------------------
# 6. Background tasks: /trigger-task returns immediately
# ---------------------------------------------------------------------------
async def _heavy_work(task_id: str):
    await asyncio.sleep(3)
    logger.info("✅ Background task %s complete", task_id)


async def trigger_task(request):
    task_id = str(uuid.uuid4())[:8]
    task = BackgroundTask(_heavy_work, task_id)
    return JSONResponse({"status": "accepted", "task_id": task_id}, background=task)


# ---------------------------------------------------------------------------
# 7. MCP server mounted at /mcp
# ---------------------------------------------------------------------------
mcp = FastMCP("Lightning Talk")

@mcp.tool()
def ml_predict(feature1: float, feature2: float, feature3: float, feature4: float) -> dict:
    """Make a prediction using the pre-loaded ML model."""
    if model_state.model is None:
        return {"error": "model not loaded"}
    features = [feature1, feature2, feature3, feature4]
    pred = int(model_state.model.predict([features])[0])
    return {"prediction": pred}


@mcp.tool()
def get_model_info() -> dict:
    """Return information about the loaded ML model."""
    if model_state.model is None:
        return {"error": "model not loaded"}
    return {
        "type": type(model_state.model).__name__,
        "n_estimators": model_state.model.n_estimators,
        "n_features": model_state.model.n_features_in_,
    }


# ---------------------------------------------------------------------------
# Assemble ASGI app
# ---------------------------------------------------------------------------
_home = str(Path(__file__).parent / "home.py")

app = App(
    _home,
    lifespan=lifespan,
    routes=[
        Route("/predict", predict, methods=["POST"]),
        Route("/trigger-task", trigger_task, methods=["POST"]),
        Mount("/api", app=api),
        WebSocketRoute("/ws/counter", ws_counter),
        Mount("/mcp", app=mcp.sse_app()),
    ],
    middleware=[
        Middleware(RequestTimingMiddleware),
    ],
)
