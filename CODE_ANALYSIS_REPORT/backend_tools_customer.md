# `backend/tools/customer.py`

## Purpose and role
Normalizes customer phones/names, retrieves customer details, and returns booking history.

## Line-by-line analysis
- Lines 1-3: imports regex/datetime and repositories.
- Lines 10-25: `normalize_phone_number()` accepts ten digits or a 12-digit `91` prefix after stripping punctuation; otherwise raises.
- Lines 32-37: collapses whitespace in names, returning empty text for `None`.
- Lines 44-47: `validate_phone()` delegates to phone normalization.
- Lines 54-84: `get_customer()` validates phone, queries by phone, and returns found/not-found dictionaries.
- Lines 91 onward: `get_customer_bookings()` validates phone, resolves customer, obtains sorted bookings, builds history entries, and returns them.

## Risks
The history loop uses `booking.resource_id`, which may be a Peewee foreign-key descriptor/value behavior different from the desired explicit resource ID; it should be verified against runtime model behavior. The function does not filter cancelled bookings. It exposes all booking history for anyone who knows a phone number, so API-level authorization is important. The nested dictionary indentation is inconsistent but does not change Python block meaning.
