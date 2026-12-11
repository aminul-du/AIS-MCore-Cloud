# Control plane API

Python 3.11+ FastAPI starter. Local-only development; no credentials or provider writes.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn mcore_api.main:app --reload --host 127.0.0.1 --port 8080
pytest
```

Endpoints: `GET /health`, `GET /api/v1/providers`. Authentication and tenant authorization are not implemented. Keep loopback-only.
