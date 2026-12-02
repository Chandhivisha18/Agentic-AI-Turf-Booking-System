# `tests/test_conversation_context.py`

Tests planner/session behavior across turns: preserving booking details, isolating sessions, selective reset, same-date availability follow-up, and corrections to time/date/duration while retaining customer data. It asserts intents, entities, missing fields, and state. It is deterministic/in-memory and does not need the database, making it one of the stronger isolated test groups.
