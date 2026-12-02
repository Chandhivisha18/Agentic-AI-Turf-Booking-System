# `tests/test_cancellation_boundary.py`

Monkeypatches repository lookup and verifies cancellation exactly two hours before a booking is allowed. It temporarily mutates a seeded booking and restores its status in `finally`. This is the discriminating boundary test for the `<= deadline` condition, but it relies on `BKG1001` and shared database state.
