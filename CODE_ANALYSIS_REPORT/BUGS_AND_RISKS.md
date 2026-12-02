# Bugs and Risks

Findings are based on current source inspection; application code was not modified.

## Critical

### Booking race condition
`backend/tools/availability.py` checks existing bookings before `backend/tools/booking.py` inserts a new row. The insertion transaction starts after the check and has no visible row lock or database exclusion constraint. Concurrent requests can both pass availability and create overlapping bookings.

### Client-controlled session state
`backend/api/routes.py` accepts arbitrary `session_id` values and `backend/agent/session.py` stores them in a process-global dictionary. Without authentication, a caller who guesses another ID may read remembered phone/name context. State is lost on restart and is not shared across workers.

### Incomplete dependency/deployment contract
`requirements.txt` declares only `chromadb`, while source imports FastAPI, Pydantic, Peewee, dotenv, Streamlit, Requests, Sentence Transformers, Ollama, and testing packages. Empty `docker-compose.yml` cannot provision PostgreSQL or services.

## High

### Unbounded LLM loop
`backend/agent/agent.py` has a `while True` Ollama tool loop with no maximum iteration count, timeout, or cancellation handling.

### RAG import/startup side effects
`backend/rag/embeddings.py`, `ingest.py`, and `retriever.py` initialize heavyweight/model/vector resources at import time. API import can be slow or fail before serving health checks.

### Working-directory-dependent paths
RAG modules and `agent.py` use relative `data/knowledge_base` and `chroma_db` paths. Starting the server from another directory can search a different/empty store.

### Financial precision boundary
Money is stored as Decimal but converted to float in pricing, booking, rental, status, and response formatters. Floats can introduce rounding artifacts if reused for calculations or settlement.

### Membership trust boundary
Pricing/rescheduling accept `is_member`; the booking wrapper verifies a claim only when true. Direct tool/business callers can supply a false/true value without a consistent membership lookup. Fixed 15% values are duplicated across policy, prompt, knowledge text, and code.

### Waitlist is only an offer
Cancellation marks an entry `offered`; no acceptance expiry, payment, or automatic booking exists. Offer selection and cancellation are not atomic and can be duplicated under concurrency.

### Equipment inventory race
Availability is calculated from existing rentals, then rental insertion occurs in a transaction without repeating the check or locking inventory. Rental IDs can collide because timestamp generation has one-second resolution.

### Missing authorization
Booking status, cancellation, history, reset, and rental operations are reachable through identifiers/phone values without an ownership/authentication layer.

## Medium

### Duplicate/unreachable pricing validators
`backend/tools/pricing.py` has a second date-validation block after an earlier return/raise and a second start-time block after an earlier return/raise. These statements are unreachable and signal maintenance drift.

### Empty/unused modules
`backend/config.py`, six schema modules, `backend/tools/knowledge_base.py`, and `tests/test_rag.py` are empty. Empty intended boundaries can mislead maintainers and cause import failures if callers assume exports.

### Duplicate initialization scripts
`init_db.py`, `create_tables.py`, and `create_waitlist_table.py` provide overlapping partial/full schema creation with inconsistent error handling and cleanup.

### Policy contradictions
Cancellation text says at least two hours, while the error message says more than two hours. Knowledge membership text says all bookings while code/prompt excludes equipment. Equipment policy supports advance reservation, but booking flow creates rentals separately.

### Test isolation gaps
Many tests require mutable seeded rows; some mutate shared bookings, waitlist fixtures delete matching rows, session tests share global state, strict xfails deliberately do not execute live integration, and `test_rag.py` is empty.

### Sensitive logging
Dispatcher prints arguments/results and knowledge search prints retrieved context. These may include phone numbers, names, booking identifiers, and internal policy text.

## Low/maintainability
- Hard-coded resource aliases and tool descriptions can drift from JSON data.
- Status/type values are free-form strings without enums/constraints.
- `opening_hours` is stored as parseable text rather than structured times.
- API health is static and does not check dependencies.
- README and compose files are empty; operational setup is undocumented.
- Historical `TEST_REPORT.md` is valuable but should not be treated as current executable evidence.
