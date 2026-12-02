# `tests/conftest.py`

Defines shared fixture `isolated_booking`. It searches candidate dates/resources/times, creates a booking, yields it, and deletes only the created booking IDs during cleanup. It imports Peewee `Booking`, availability, and booking tools.

The fixture exercises real database/business logic rather than mocking. It is useful for tests needing a temporary confirmed booking, but can fail when candidate slots are occupied and depends on seeded PostgreSQL state. Cleanup is targeted but not a transaction/rollback boundary.
