# Streamlit Starlette Backend — Lightning Talk Demo

Two side-by-side Streamlit apps demonstrating what the new Starlette/ASGI backend (introduced in v1.57) unlocks compared to the old Tornado backend.

## Running the apps

**Old app** — Tornado backend (Streamlit 1.44), port 8501:
```bash
cd app_old
uv run streamlit run app/main.py
```

**New app** — Starlette/ASGI backend (Streamlit 1.57+), port 8502:
```bash
cd app_new
uv run uvicorn app.main:app --port 8502
```

Open both in side-by-side browser tabs for the demo.

## The 7 feature pages

| # | Feature | Old (Tornado) | New (Starlette) |
|---|---------|--------------|----------------|
| 1 | **Lifespan events** | `@st.cache_resource` cold start — first user waits | Startup hook loads model before first request |
| 2 | **Custom REST endpoints** | Requires a separate Flask/FastAPI process | `/predict` defined inline, same port |
| 3 | **Middleware** | Auth guard copy-pasted into every page | Single `RequestTimingMiddleware` covers all routes |
| 4 | **FastAPI mounting** | Not possible — different concurrency models | Full FastAPI sub-app at `/api`, Swagger UI at `/api/docs` |
| 5 | **Custom WebSocket** | Polling loop with `st.rerun()` + `time.sleep()` | Server-pushed counter via `/ws/counter` endpoint |
| 6 | **Background tasks** | Blocking operation freezes the UI | `BackgroundTask` returns immediately, runs after response |
| 7 | **MCP server** | Not possible — no route extensibility | MCP server mounted at `/mcp`, tools share in-process state |

## Project structure

```
lightning_talk_streamlit/
├── app_old/                  # uv project, streamlit==1.44.0
│   └── app/
│       ├── main.py           # home page
│       └── pages/            # 7 limitation demo pages
├── app_new/                  # uv project, streamlit>=1.57
│   └── app/
│       ├── main.py           # ASGI entry — all 7 features wired here
│       ├── home.py           # Streamlit home page
│       ├── model_state.py    # shared state (model loaded via lifespan)
│       └── pages/            # 7 capability demo pages
└── docs/
    └── superpowers/
        ├── specs/            # design spec
        └── plans/            # implementation plan
```

## app_new custom routes

| Route | Method | Description |
|-------|--------|-------------|
| `/predict` | POST | ML prediction — `{"features": [f1, f2, f3, f4]}` |
| `/trigger-task` | POST | Fires a background task, returns immediately |
| `/api/docs` | GET | FastAPI Swagger UI |
| `/api/status` | GET | API health check |
| `/ws/counter` | WS | Server-pushed counter (1/sec) |
| `/mcp` | SSE | MCP server — tools: `ml_predict`, `get_model_info` |
