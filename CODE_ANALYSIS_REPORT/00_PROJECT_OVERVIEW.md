# Turf Booking Agent Project Overview

## Project purpose
This project implements a turf/court booking assistant. Customers can ask for availability, prices, bookings, status, cancellation, rescheduling, customer history, membership information, equipment rental, and waitlist operations through a Streamlit UI and FastAPI backend.

## Complete relevant structure
```text
backend/
  main.py
  config.py
  date_utils.py
  api/__init__.py
  api/routes.py
  agent/agent.py
  agent/ollama_client.py
  agent/planner.py
  agent/prompts.py
  agent/session.py
  agent/tool_dispatcher.py
  agent/tool_schemas.py
  agent/tools.py
  database/db.py
  database/models.py
  database/init_db.py
  database/create_tables.py
  database/create_waitlist_table.py
  database/check_tables.py
  database/seed.py
  database/seed_equipment.py
  database/seed_membership.py
  database/repositories/*.py
  rag/embeddings.py
  rag/ingest.py
  rag/retriever.py
  schemas/*.py
  tools/*.py
frontend/streamlit_app.py
data/
  resources.json
  bookings_seed.json
  customers.csv
  knowledge_base/*.txt
tests/*.py
README.md
requirements.txt
TEST_REPORT.md
docker-compose.yml
```

Generated/environment material excluded from line-by-line source analysis: `venv/`, bytecode caches, `.pytest_cache/`, Chroma SQLite/index binaries, and `.env` values. The Word notes file is included with limited analysis because its text was not exposed by the available reader.

## Technology stack actually visible in source
- Python
- FastAPI and Pydantic for HTTP validation/API
- Streamlit and Requests for the UI/client
- Peewee ORM with PostgreSQL
- ChromaDB persistent vector store
- Sentence Transformers `all-MiniLM-L6-v2` embeddings
- Ollama with fixed model `llama3.1:8b`
- Pytest tests

`requirements.txt` declares only `chromadb`, so the manifest does not describe the full imported stack.

## Main execution flow
1. ASGI imports `backend.main:app`.
2. `backend.main` includes `backend.api.routes.router`.
3. Route import loads `backend.agent.agent`, which imports RAG modules and may load the embedding model/Chroma at import time.
4. Streamlit sends a message and UUID session ID to `POST /chat`.
5. `run_agent()` reads in-process `session_store` state and calls deterministic `plan_message()`.
6. The planner extracts intent/entities and either asks for missing fields, returns an out-of-domain/informational response, or dispatches a validated tool.
7. Agent wrappers validate with Pydantic and call business tools/repositories/models.
8. Critical booking responses are formatted deterministically. Unresolved cases use Ollama tool calling and `SYSTEM_PROMPT`.
9. RAG questions embed the query, search Chroma, filter/deduplicate chunks, and return grounded source text.

## Entry points
- FastAPI: `backend/main.py`, ASGI object `app`.
- API routes: `backend/api/routes.py`.
- Agent: `backend/agent/agent.py`, function `run_agent`.
- Streamlit: `frontend/streamlit_app.py`.
- Database initialization: `backend/database/init_db.py`.
- Data seed: `backend/database/seed.py`, `seed_equipment.py`, `seed_membership.py`.
- RAG ingestion: `backend/rag/ingest.py`.
- Tests: `pytest` over `tests/`.

## Architectural relationship
The project is a hybrid deterministic/LLM system. Python policy and persistence code is the source of truth for real-time operations. The LLM is a flexible interface and tool selector, not the database or booking authority. However, policy text is duplicated across source files, prompts, and knowledge documents, so synchronization is a major maintenance concern.
