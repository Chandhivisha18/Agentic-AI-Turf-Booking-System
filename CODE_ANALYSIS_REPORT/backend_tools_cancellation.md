# `backend/tools/cancellation.py`

## Purpose and role
Cancels an existing booking when at least two hours remain and then offers the released slot to the highest-priority waitlist entry.

## Flow
- Imports datetime utilities, booking repository, and waitlist helpers.
- `CANCELLATION_NOTICE_HOURS=2` defines the cutoff.
- `cancel_booking()` validates ID, returns a structured not-found/already-cancelled result, computes the booking start/deadline, and allows `current_datetime <= deadline`.
- It updates status to `cancelled`, finds the next waitlisted entry, calls `allocate_waitlist_slot()`, and returns cancellation details plus an offer status.

## Risks
The error message says “more than 2 hours” while the condition allows exactly two hours; the condition matches the documented “at least two hours” interpretation better than the message. Cancellation and waitlist offering are separate operations with no surrounding transaction. The allocation changes waitlist state to offered but does not create a booking, collect payment, or expire the offer. There is no ownership check connecting the caller to the booking.
