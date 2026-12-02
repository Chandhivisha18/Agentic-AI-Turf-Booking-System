# `tests/test_advance_booking_boundaries.py`

Uses frozen-date/monkeypatch helpers to verify `book_slot` and the agent booking wrapper: non-members can book exactly three days ahead but not four; verified members can book exactly seven days ahead but not eight. Assertions check success or error messages, and successful temporary bookings are deleted. It tests the advance-window policy boundary and membership verification, but depends on seeded database/customer/resource state and manual cleanup.
