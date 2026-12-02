# `backend/tools/waitlist.py`

## Purpose and role
Provides agent-facing waitlist status, priority selection, and offer allocation.

## Line-by-line analysis
- Lines 1-5: imports repository query/offer functions.
- Lines 8-28: `get_next_waitlisted_customer()` returns the highest-priority entry or `None`; despite its name it returns an entry, not only a customer.
- Lines 31-52: `get_waitlist_status()` finds a customer’s entries by phone and serializes slot/priority/status fields.
- Lines 55-83: `allocate_waitlist_slot()` offers the highest-priority entry or returns a no-entry result; it explicitly states that no booking is confirmed.

## Risks
The naming mismatch can confuse callers: cancellation stores `next_waitlisted_customer` but receives an entry object. Waitlist status always returns success even when the phone is unknown because the repository returns an empty list. No acceptance, expiration, payment, or booking-conversion flow exists. Priority is based on stored `is_member`, not a fresh membership verification.
