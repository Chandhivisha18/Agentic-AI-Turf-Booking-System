# `backend/api/routes.py`

## Purpose and role
Defines the FastAPI HTTP contract for health, chat, and session reset.

## Line-by-line analysis
- Lines 1-4: imports FastAPI routing/errors, Pydantic models, and `run_agent`.
- Lines 9-12: `GET /health` returns a static healthy JSON object; it does not check database/Ollama/RAG health.
- Lines 15-27: `ChatRequest` requires a nonempty message and session ID with minimum length one.
- Lines 30-35: `ResetRequest` defines an optional-looking request model field with default session ID.
- Lines 38-42: `/chat` rejects whitespace-only messages with 422.
- Lines 44-55: calls `run_agent`; catches every exception and returns HTTP 503 with a generic message; successful responses contain `response`.
- Lines 58-68: `/reset` accepts a request or `None`, clears the selected in-memory session, and returns success/session ID.

## Risks
The broad `/chat` exception handler hides diagnostic details and maps validation/programming/database/LLM failures alike to 503. Session IDs are client-controlled and unauthenticated. `/health` can report healthy while dependencies are unavailable. There are no request length/rate limits, CORS/authentication settings, structured logging, or API response schemas. Resetting another user’s predictable session ID is possible without an external identity boundary.
