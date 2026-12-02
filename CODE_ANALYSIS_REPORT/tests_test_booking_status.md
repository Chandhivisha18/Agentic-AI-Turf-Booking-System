# `tests/test_booking_status.py`

Tests confirmed and cancelled seeded bookings, unknown booking IDs, empty IDs, and `None`. It exercises `get_booking_status` and checks complete details, normalized status, structured not-found output, and validation errors. It depends on persistent rows `BKG1001` and `BKG1003`, so database seed drift can invalidate results.
