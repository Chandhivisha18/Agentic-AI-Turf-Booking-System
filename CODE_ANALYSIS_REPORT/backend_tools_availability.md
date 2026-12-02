# `backend/tools/availability.py`

## Purpose and role
Validates a requested slot and returns resources with no confirmed booking conflict. It enforces date/time format, holidays, positive integer duration, minimum duration, opening hours, and a ten-minute post-booking buffer.

## Imports and helpers
Imports `datetime/timedelta`, `ResourceRepository`, `Booking`, and shared policy helpers. `_parse_date()` accepts date-like objects or ISO text; `_parse_time()` accepts time-like objects or `HH:MM`; `_parse_opening_hours()` parses `HH:MM-HH:MM` text.

## Main flow
`check_availability()`:
1. Normalizes date and rejects configured holidays.
2. Normalizes time and validates duration, explicitly rejecting booleans because `bool` subclasses `int`.
3. Builds start/end datetimes.
4. Selects one resource by ID, resources by exact type, or all resources.
5. For each resource, enforces minimum duration and opening bounds.
6. Queries only `confirmed` bookings for that resource/date.
7. Skips `exclude_booking_id` for rescheduling.
8. Treats a requested slot as conflicting when it overlaps the existing interval extended by ten minutes.
9. Returns serializable resource/slot dictionaries.

## Important code groups
- Lines 14-47: format normalization and errors.
- Lines 86-150: required input checks and end-time calculation.
- Lines 154-207: resource selection.
- Lines 214-293: policy/opening-hour checks.
- Lines 296-399: overlap and buffer comparison.
- Lines 407-443: result construction.

## Risks and edge cases
- `resource_type` matching is exact and may miss case variants.
- A resource with closing time earlier than opening time cannot represent overnight hours.
- The function raises on the first resource failing minimum duration/opening policy instead of returning other valid resources; this matters when querying all resource types.
- Availability is a read-before-write check; concurrent bookings can still race because no database constraint/lock is visible here.
- `hourly_rate` is converted to float for the response, which can lose money precision even though storage uses Decimal.
