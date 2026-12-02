# `backend/agent/tools.py`

## Purpose and role
Adapts business functions to validated agent tool calls. It defines Pydantic validation, customer/membership checks, waitlist operations, RAG search, metadata, and the `TOOL_FUNCTIONS` registry.

## Important flow
- Imports business tools, repositories, UUID/datetime utilities, RAG retrieval, and all input schemas.
- `_validate_resource_id()` checks a requested ID and constructs a supported-ID error.
- Availability/pricing/booking wrappers validate Pydantic input, call business functions, and return structured validation/value errors.
- `booking_tool()` verifies membership when `is_member=True`, normalizes phone/name, verifies supplied name against the registered customer, then calls `book_slot()`.
- Status/cancel/reschedule/history/membership/equipment wrappers follow the same validation/error pattern.
- Waitlist registration verifies the customer/membership, parses date/time, generates a waitlist ID, and stores membership priority. Status and allocation adapt their corresponding tools.
- Knowledge search validates question/top-k, calls RAG retrieval, prints retrieved context, and returns chunks.
- Function metadata attaches `input_model` and descriptions. `TOOL_FUNCTIONS` registers 13 names.

## Risks
The wrappers trust the `is_member` flag for pricing/rescheduling and booking only verifies membership when the flag is true; a false flag simply denies discount. `booking_tool()` verifies name only when supplied, not as a mandatory identity factor. `_validate_resource_id()` assumes there is at least one supported resource when formatting the final item. Raw validation details and exception messages can reveal implementation details. RAG chunks are printed to stdout. Waitlist registration does not visibly validate resource/date availability or duplicate semantics beyond the repository. Registry comments label waitlist knowledge as “TOOL 10” after earlier tools, a documentation inconsistency.
