# autopilot-fastapi-demo

Python 3.12 + FastAPI + Uvicorn REST API demo for AutoPilot.

## Endpoints
- `GET /` — Service metadata
- `GET /api/hello` — Greeting response
- `GET /api/status` — Status & item count
- `GET /health` — Health check (`{"status":"UP"}`)
- `GET /api/items`, `POST /api/items`, `DELETE /api/items/{id}` — In-memory CRUD

## Local Run
`pip install -r requirements.txt && pytest && uvicorn app.main:app --host 0.0.0.0 --port 8080`
