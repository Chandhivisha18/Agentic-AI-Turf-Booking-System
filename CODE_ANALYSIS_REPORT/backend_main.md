# `backend/main.py`

## Purpose and role
Creates the FastAPI application object and registers the API router.

## Line-by-line analysis
- Line 1: imports `FastAPI`.
- Line 3: imports `router` from `backend.api.routes`.
- Lines 8-13: constructs `app` with title, description, and version metadata.
- Lines 19-20: includes all routes defined by the router.

## Execution flow
An ASGI server imports `app`; importing routes imports the agent, which imports RAG/embedding modules and may initialize model/vector resources. This means startup cost and failures can occur during import before a request.

## Risks
There is no lifespan startup/shutdown handler, CORS configuration, authentication, rate limiting, or database initialization. The app assumes external setup has already created tables and Chroma content.
