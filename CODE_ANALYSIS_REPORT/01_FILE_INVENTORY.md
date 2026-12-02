# Turf Booking Agent File Inventory

Status values: `Inventory created`, `Analyzed`, `Limited analysis`, or `Excluded`.

This inventory was created from the repository tree before application-code analysis. Application files were not modified.

## Application and Configuration Files

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `README.md` | Markdown | Project documentation; currently empty | High | Analyzed |
| `requirements.txt` | Dependency manifest | Python package dependencies | High | Analyzed |
| `docker-compose.yml` | YAML | Container orchestration configuration; currently empty | Medium | Analyzed |
| `.gitignore` | Git configuration | Ignored files and directories | Medium | Analyzed |
| `backend/main.py` | Python | FastAPI application entry point | Critical | Analyzed |
| `backend/config.py` | Python | Application configuration and environment values | Critical | Analyzed |
| `backend/date_utils.py` | Python | Date and time parsing/utility logic | High | Analyzed |
| `backend/api/__init__.py` | Python | API package initializer | Low | Analyzed |
| `backend/api/routes.py` | Python | FastAPI routes and request handling | Critical | Analyzed |
| `frontend/streamlit_app.py` | Python | Streamlit user interface and backend client flow | Critical | Analyzed |

## Agent Files

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `backend/agent/agent.py` | Python | Agent orchestration and final response flow | Critical | Analyzed |
| `backend/agent/ollama_client.py` | Python | Ollama/LLM client integration | Critical | Analyzed |
| `backend/agent/planner.py` | Python | Deterministic intent/entity planning | Critical | Analyzed |
| `backend/agent/prompts.py` | Python | Prompt templates and prompt construction | High | Analyzed |
| `backend/agent/session.py` | Python | Conversation session/context state | Critical | Analyzed |
| `backend/agent/tool_dispatcher.py` | Python | Tool-name to callable dispatch | Critical | Analyzed |
| `backend/agent/tool_schemas.py` | Python | Tool-calling schemas and registry | Critical | Analyzed |
| `backend/agent/tools.py` | Python | Agent-facing tool wrappers | Critical | Analyzed |

## Database Files

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `backend/database/db.py` | Python | Peewee engine/session setup | Critical | Analyzed |
| `backend/database/models.py` | Python | ORM models and relationships | Critical | Analyzed |
| `backend/database/init_db.py` | Python | Database initialization | High | Analyzed |
| `backend/database/create_tables.py` | Python | Table creation script | High | Analyzed |
| `backend/database/create_waitlist_table.py` | Python | Waitlist table creation script | High | Analyzed |
| `backend/database/check_tables.py` | Python | Database inspection/check script | Medium | Analyzed |
| `backend/database/seed.py` | Python | Base seed-data loader | High | Analyzed |
| `backend/database/seed_equipment.py` | Python | Equipment seed-data loader | High | Analyzed |
| `backend/database/seed_membership.py` | Python | Membership seed-data loader | High | Analyzed |
| `backend/database/repositories/booking_repository.py` | Python | Booking persistence queries | Critical | Analyzed |
| `backend/database/repositories/customer_repository.py` | Python | Customer persistence queries | Critical | Analyzed |
| `backend/database/repositories/equipment_repository.py` | Python | Equipment persistence queries | High | Analyzed |
| `backend/database/repositories/membership_repository.py` | Python | Membership persistence queries | High | Analyzed |
| `backend/database/repositories/resource_repository.py` | Python | Resource persistence queries | Critical | Analyzed |
| `backend/database/repositories/waitlist_repository.py` | Python | Waitlist persistence queries | Critical | Analyzed |
| `backend/database/repositories/test_booking_repository.py` | Python test | Repository-level booking tests | High | Analyzed |
| `backend/database/repositories/test_customer_repository.py` | Python test | Repository-level customer tests | High | Analyzed |
| `backend/database/repositories/test_resource_repository.py` | Python test | Repository-level resource tests | High | Analyzed |

## Schema Files

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `backend/schemas/agent.py` | Python | Agent request/response validation models | High | Analyzed |
| `backend/schemas/booking.py` | Python | Booking schemas | Critical | Analyzed |
| `backend/schemas/customer.py` | Python | Customer schemas | High | Analyzed |
| `backend/schemas/equipment.py` | Python | Equipment schemas | High | Analyzed |
| `backend/schemas/membership.py` | Python | Membership schemas | High | Analyzed |
| `backend/schemas/reschedule.py` | Python | Rescheduling schemas | High | Analyzed |

## Business Tools

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `backend/tools/availability.py` | Python | Availability checks and overlap/buffer validation | Critical | Analyzed |
| `backend/tools/booking.py` | Python | Booking creation and booking policy enforcement | Critical | Analyzed |
| `backend/tools/booking_status.py` | Python | Booking lookup/status operations | High | Analyzed |
| `backend/tools/cancellation.py` | Python | Cancellation and waitlist-offer behavior | Critical | Analyzed |
| `backend/tools/customer.py` | Python | Customer lookup/identity operations | High | Analyzed |
| `backend/tools/equipment_rental.py` | Python | Equipment rental workflow | High | Analyzed |
| `backend/tools/knowledge_base.py` | Python | Knowledge-base query helper | High | Analyzed |
| `backend/tools/membership.py` | Python | Membership verification and lookup | High | Analyzed |
| `backend/tools/policies.py` | Python | Shared booking policy helpers | Critical | Analyzed |
| `backend/tools/pricing.py` | Python | Price and discount calculations | Critical | Analyzed |
| `backend/tools/reschedule.py` | Python | Rescheduling workflow | Critical | Analyzed |
| `backend/tools/waitlist.py` | Python | Waitlist registration/status/allocation workflow | Critical | Analyzed |

## RAG Files

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `backend/rag/embeddings.py` | Python | Embedding model integration | Critical | Analyzed |
| `backend/rag/ingest.py` | Python | Knowledge-base loading, chunking, and indexing | Critical | Analyzed |
| `backend/rag/retriever.py` | Python | Vector similarity retrieval | Critical | Analyzed |

## Data and Knowledge Base

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `data/bookings_seed.json` | JSON | Initial booking data | High | Analyzed |
| `data/customers.csv` | CSV | Initial customer data | High | Analyzed |
| `data/resources.json` | JSON | Turf/resource definitions | Critical | Analyzed |
| `data/knowledge_base/cancellation_policy.txt` | Text | Cancellation policy source | High | Analyzed |
| `data/knowledge_base/equipment_rental.txt` | Text | Equipment rental policy source | High | Analyzed |
| `data/knowledge_base/membership.txt` | Text | Membership policy source | High | Analyzed |
| `data/knowledge_base/opening_hours.txt` | Text | Opening-hours and holiday source | High | Analyzed |
| `data/knowledge_base/pricing_and_payment.txt` | Text | Pricing and payment source | High | Analyzed |
| `data/knowledge_base/waitlist_priority.txt` | Text | Waitlist-priority source; reported empty in TEST_REPORT.md | High | Analyzed |

## Tests

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `tests/conftest.py` | Python test support | Shared fixtures and test setup | Critical | Analyzed |
| `tests/test_advance_booking_boundaries.py` | Python test | Advance-booking boundary behavior | High | Analyzed |
| `tests/test_agent_domain_tools.py` | Python test | Agent domain-tool behavior | Critical | Analyzed |
| `tests/test_agent_tool_selection.py` | Python test | Agent tool-selection behavior | Critical | Analyzed |
| `tests/test_api_integration.py` | Python test | API integration behavior | Critical | Analyzed |
| `tests/test_availability_resource_filtering.py` | Python test | Resource-type filtering | High | Analyzed |
| `tests/test_availability.py` | Python test | Availability behavior | Critical | Analyzed |
| `tests/test_booking_status.py` | Python test | Booking status behavior | High | Analyzed |
| `tests/test_booking.py` | Python test | Booking workflow | Critical | Analyzed |
| `tests/test_buffer.py` | Python test | Booking buffer behavior | High | Analyzed |
| `tests/test_cancellation_boundary.py` | Python test | Cancellation cutoff boundary | High | Analyzed |
| `tests/test_cancellation.py` | Python test | Cancellation workflow | Critical | Analyzed |
| `tests/test_conversation_context.py` | Python test | Multi-turn context behavior | Critical | Analyzed |
| `tests/test_customer.py` | Python test | Customer behavior | High | Analyzed |
| `tests/test_equipment_rental.py` | Python test | Equipment rental behavior | High | Analyzed |
| `tests/test_frontend_agent_routing.py` | Python test | Frontend-to-agent routing | High | Analyzed |
| `tests/test_frontend_integration.py` | Python test | Frontend integration behavior | High | Analyzed |
| `tests/test_holidays.py` | Python test | Holiday closure behavior | High | Analyzed |
| `tests/test_informational_rag.py` | Python test | Informational RAG routing | Critical | Analyzed |
| `tests/test_invalid_inputs.py` | Python test | Invalid-input handling | High | Analyzed |
| `tests/test_membership.py` | Python test | Membership behavior | High | Analyzed |
| `tests/test_minimum_duration.py` | Python test | Minimum-duration policies | High | Analyzed |
| `tests/test_missing_information.py` | Python test | Missing-field planning | High | Analyzed |
| `tests/test_out_of_domain.py` | Python test | Out-of-domain handling | High | Analyzed |
| `tests/test_payment_requirements.py` | Python test | Payment policy behavior | Medium | Analyzed |
| `tests/test_planner.py` | Python test | Deterministic planner behavior | Critical | Analyzed |
| `tests/test_pricing.py` | Python test | Pricing calculations | Critical | Analyzed |
| `tests/test_rag.py` | Python test | RAG behavior | Critical | Analyzed |
| `tests/test_rag_coverage.py` | Python test | RAG source coverage | High | Analyzed |
| `tests/test_reschedule.py` | Python test | Rescheduling workflow | Critical | Analyzed |
| `tests/test_session_api.py` | Python test | Session API behavior | Critical | Analyzed |
| `tests/test_waitlist.py` | Python test | Waitlist behavior | Critical | Analyzed |
| `tests/test_waitlist_agent_tools.py` | Python test | Agent waitlist tools | Critical | Analyzed |
| `tests/test_waitlist_repository.py` | Python test | Waitlist repository behavior | Critical | Analyzed |

## Existing Analysis and Notes

| Path | Type | Purpose | Priority | Analysis status |
|---|---|---|---|---|
| `TEST_REPORT.md` | Markdown | Existing test/audit results and claimed changes | High | Analyzed |
| `turf agent notes.docx` | DOCX | Project notes; binary document requiring separate extraction | Medium | Limited analysis |

## Excluded Files and Folders

These were discovered but excluded from line-by-line source analysis because they are generated, environment-specific, compiled, cached, or potentially secret-bearing:

| Path | Reason |
|---|---|
| `venv/` | Local virtual environment and installed packages |
| `backend/**/__pycache__/` | Python bytecode cache |
| `.pytest_cache/` | Pytest-generated cache |
| `chroma_db/chroma.sqlite3` | Generated/vector-store database artifact |
| `chroma_db/51a898c7-5973-436e-aa5b-23755178b18c/` | Generated Chroma index/binary artifacts |
| `.env` | Environment-specific configuration and possible secrets; usage will be audited from source without exposing values |

## Coverage Summary

- Inventory rows verified: 108 files/folders, including 102 relevant files and 6 excluded artifacts/environment paths.
- Relevant files with full individual reports: 101.
- Relevant file with limited analysis: 1 (`turf agent notes.docx`, binary text unavailable through the workspace reader).
- Excluded generated/environment artifacts: 6, listed above. No SQL files were discovered.
- Cross-cutting reports completed: overview, project data flow, database flow, agent/RAG flow, bugs/risks, and learning roadmap.
- Coverage conclusion: every relevant source/configuration/data/test/documentation path has an individual report; the only limited item is the binary Word notes file.
- Application code changed: none. All created/modified files are under `CODE_ANALYSIS_REPORT`.
