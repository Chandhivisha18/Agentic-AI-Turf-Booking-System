# `tests/test_api_integration.py`

Uses FastAPI `TestClient` against `backend.main.app`. Tests `GET /health`, `POST /reset`, and controlled `/chat` failure when `run_agent` is patched to raise. Assertions check HTTP codes, JSON status, and generic error text. It avoids live Ollama for failure testing, but does not prove successful end-to-end chat or authentication.
