# AIML Intern Learning Roadmap

## 1. Python foundations
Learn imports/packages, functions, classes, dataclasses, dictionaries/lists, exceptions, context managers, regular expressions, `datetime`, `Decimal`, and type annotations. Start with `backend/date_utils.py`, `backend/tools/customer.py`, and `backend/agent/session.py`.

Exercise: write small tests for phone/date/time/duration normalization and explain each branch.

## 2. Web APIs
Learn HTTP methods/status codes, JSON, Pydantic validation, FastAPI routing, ASGI, and client-server error handling. Study `backend/main.py`, `backend/api/routes.py`, and `frontend/streamlit_app.py`.

Exercise: trace one `/chat` request from Streamlit through the route and back; list every possible error response.

## 3. Relational databases and ORM
Learn tables/keys/foreign keys, joins, indexes, transactions, isolation, constraints, migrations, and ORM query construction. Study `database/models.py`, `db.py`, repositories, and seed scripts.

Exercise: draw the seven-table ER diagram and write SQL/Peewee queries for customer history and overlapping bookings.

## 4. Booking-domain logic
Learn interval overlap mathematics, boundary conditions, time zones, money arithmetic, idempotency, and concurrency. Study availability, booking, cancellation, reschedule, pricing, equipment, and waitlist tools.

Exercise: design a transaction-safe booking creation test that runs two concurrent requests for the same resource/time.

## 5. Testing
Learn pytest fixtures, monkeypatching, parametrization, cleanup, deterministic clocks, integration tests, and expected failures. Study `tests/conftest.py`, booking tests, buffer tests, planner tests, and strict xfails.

Exercise: replace one seeded-row dependency with a fixture-created isolated database record and add a test for the missing behavior.

## 6. Agentic AI
Learn intent classification, entity extraction, tool schemas, function calling, deterministic orchestration, prompt boundaries, retries, and hallucination control. Study `planner.py`, `tools.py`, `tool_dispatcher.py`, `agent.py`, and `prompts.py`.

Exercise: trace a booking message through planner entities, `planner_tool_arguments`, Pydantic validation, and `book_slot`; compare this with an Ollama tool-call path.

## 7. RAG
Learn document preprocessing, section-aware chunking, overlap, embedding vectors, similarity metrics, metadata filters, retrieval evaluation, grounding, and model lifecycle. Study `rag/embeddings.py`, `ingest.py`, `retriever.py`, and knowledge documents.

Exercise: add a small retrieval evaluation set with expected source documents and test precision/recall; investigate the meaning of the `1.5` distance threshold.

## 8. Production security and reliability
Learn authentication/authorization, secret handling, PII minimization, logging redaction, rate limiting, request limits, timeouts, retries, health checks, deployment configuration, and observability.

Exercise: threat-model client-controlled session IDs, phone-based history, booking IDs, printed tool arguments, and API exception handling.

## Recommended order
1. Read the project overview and data flow.
2. Run isolated planner/pricing tests.
3. Learn models/repositories and seed data.
4. Trace availability and booking end to end.
5. Study API/frontend integration.
6. Study deterministic agent/tool flow.
7. Study RAG ingestion/retrieval.
8. Revisit the risks report and design concurrency/security tests.

## Capstone exercise
Implement a design document, without immediately changing production code, for an authenticated, transaction-safe booking workflow that verifies membership from the database, prevents overlapping bookings under concurrency, records payment state, and turns a waitlist offer into an expiring accepted booking. Include schema changes, API contracts, tests, and failure handling.
