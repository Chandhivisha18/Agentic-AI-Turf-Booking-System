# `backend/tools/booking.py`

## Purpose and role
Creates confirmed bookings after validating customer, resource, date/time, duration, advance window, holiday, availability, and calculated price.

## Main flow and code groups
- Lines 1-22: imports validation, repositories, models, availability, pricing, and policies.
- Lines 30-80: parse date/time, positive integer duration, and nonempty phone.
- Lines 83-118: `_validate_advance_booking_window()` uses today, allowing 3 days for non-members and 7 for members, inclusive.
- Lines 125-136: generates a random `BKG-XXXXXXXX` ID.
- Lines 139-217: `book_slot()` validates phone/resource/date/holiday/window/time/duration and prevents a booking crossing midnight.
- Lines 229-249: resolves the customer by normalized phone.
- Lines 258-278: rechecks availability for the requested resource.
- Lines 286-296: calculates price and converts the returned value to Decimal.
- Lines 304-330: creates the booking inside `database.atomic()`.
- Lines 338-381: returns a confirmation dictionary with IDs, names, times, duration, and float price.

## Current behavior
Membership status is supplied as `is_member`; this function does not itself verify that the phone owns an active membership. Agent-level wrappers may perform that verification. Payment is not processed or recorded.

## Risks
The availability read happens before the transaction, so two concurrent callers can both pass and create overlapping bookings. No database-level overlap constraint is visible. `_validate_advance_booking_window()` uses `date.today()` directly. Price is returned as float. The transaction covers insertion but not the earlier availability/price decisions. Customer name is not an input here, so identity/name verification must occur upstream.
