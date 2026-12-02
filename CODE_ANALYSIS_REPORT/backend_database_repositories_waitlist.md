# `backend/database/repositories/waitlist_repository.py`

## Purpose and role
Implements persistence and priority behavior for peak-hour waitlist entries.

## Imports
Imports waitlist/customer/resource models and `CustomerRepository` for phone-based customer lookup.

## Line-by-line analysis
- Lines 8-31: `add_to_waitlist()` resolves customer/resource and raises clear errors when missing.
- Lines 33-59: checks for an existing `waiting` entry for the same customer/resource/date/start slot and rejects duplicates.
- Lines 61-73: creates a waiting entry with duration and membership priority flag.
- Lines 76-107: `get_waitlist_entries()` filters same slot and waiting status, ordering members first and then earliest `created_at`.
- Lines 109-130: `get_next_waitlisted_customer()` returns the first entry’s customer or `None`.
- Lines 133-150: `get_customer_waitlist_entries()` normalizes a phone through `CustomerRepository` and returns that customer’s entries newest first, or an empty list for an unknown phone.
- Lines 153-171: `offer_waitlist_entry()` selects the highest-priority waiting entry, changes it to `offered`, saves, and returns it.
- Lines 172 onward: `cancel_waitlist_entry()` loads by ID, rejects missing/non-waiting entries, marks the row cancelled, saves, and returns it.

## Risks
Priority is stored as a caller-supplied boolean rather than derived from a currently valid membership. Offering is a read-then-update operation without a transaction or row lock, so two workers could offer the same entry. There is no expiration/acceptance/payment workflow here. The missing blank line before `cancel_waitlist_entry()` is a style issue, not a behavioral issue.
