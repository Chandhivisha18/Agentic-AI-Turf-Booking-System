# `backend/tools/reschedule.py`

## Purpose and role
Moves one confirmed booking once, preserving its duration, validating the new slot, recalculating price, and marking `rescheduled=True`.

## Flow
- Validation helpers accept booking ID strings, date/datetime/date values, and `HH:MM` times.
- `reschedule_booking()` returns structured error dictionaries rather than raising for most invalid operational states.
- It checks existence, confirmed status, one-time reschedule flag, current time, and a two-hour original-slot deadline.
- It derives original duration, checks availability with `exclude_booking_id`, calculates new price, updates date/start/end/price/flag, and returns the updated booking.

## Risks
The method does not use a database transaction around availability and update, so concurrent changes can race. It accepts `is_member` from the caller and can recalculate a discount without independently verifying membership. It does not explicitly enforce an advance-booking window for the new date, relying on availability policies only. Related equipment rentals are not moved or revalidated. The original booking status is preserved through the update whitelist, but a failed update could return an unexpected `None` and then cause an attribute error outside the guarded call.
