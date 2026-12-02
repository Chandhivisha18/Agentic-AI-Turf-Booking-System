# `tests/test_availability.py`

Covers available football slots, complete/partial overlaps, exact end/start boundaries, slots after bookings, outside opening hours, invalid resource/date/time/duration/negative duration, resource-type filtering, and cancelled bookings not blocking availability. It calls `check_availability` directly and asserts returned resources, empty lists, or `ValueError`. Most cases rely on fixed seeded bookings such as `BKG1001`/`BKG1003`; it creates no isolated database state.
