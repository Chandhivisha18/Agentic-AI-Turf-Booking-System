# `tests/test_buffer.py`

Creates an isolated confirmed booking and verifies the ten-minute policy: starts at 0, 5, and 9 minutes are rejected; 10 and 11 minutes are allowed; overlap is rejected. It also checks cancelled/different-resource bookings do not block and validates persisted booking fields. Fixture cleanup removes created rows, though it still relies on fixed customer/resource/date choices.
