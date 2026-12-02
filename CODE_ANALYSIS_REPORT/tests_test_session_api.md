# `tests/test_session_api.py`

Uses FastAPI `TestClient` and the in-memory session store to test session-scoped chat/reset, reset with/without body, customer-memory retention/reset, new-session isolation, memory questions avoiding RAG, and same-date context. Assertions inspect HTTP results/state/response text. Several IDs are not universally cleared, so test order can influence global in-process state; it does not test multi-worker persistence.
