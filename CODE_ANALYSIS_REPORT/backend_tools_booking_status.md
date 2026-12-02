# `backend/tools/booking_status.py`

## Purpose and role
Looks up a booking by ID and returns a normalized status plus customer/resource details.

## Line-by-line analysis
- Lines 1-3: imports the booking repository.
- Lines 6-26: documents the lookup decision flow.
- Lines 30-43: rejects missing/blank IDs.
- Lines 47-59: returns a structured not-found result when no row exists.
- Lines 63-67: lowercases a non-null status.
- Lines 71-87: returns booking/customer/resource identifiers, date/time strings, and float total price.

## Risks
Access is by booking ID only; there is no customer authorization check. Converting money to float loses exact decimal semantics. A null database status is returned as null, while normal statuses are lowercased.
