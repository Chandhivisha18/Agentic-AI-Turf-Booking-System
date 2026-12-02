# `tests/test_cancellation.py`

Exercises missing booking, already-cancelled booking, cancellation five hours before start, rejection 1.5 hours before, and successful cancellation with database verification. It tests `cancel_booking` and status persistence, using current-time injection and cleanup for temporary bookings. It does not verify actual refund processing or waitlist offer acceptance/payment.
