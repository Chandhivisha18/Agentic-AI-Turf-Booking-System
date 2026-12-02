# `backend/database/repositories/membership_repository.py`

## Purpose and role
Encapsulates membership creation, lookup, active-membership selection, and updates.

## Line-by-line analysis
- Line 1: imports `date` for the current-day comparison.
- Line 3: imports the ORM model.
- Lines 6-22: `create_membership()` inserts a membership and defaults `active=True`.
- Lines 28-41: `get_customer_membership()` returns the membership with the latest end date for a customer.
- Lines 47-66: `get_active_membership()` requires the active flag and inclusive start/end date bounds for `date.today()`, then chooses the latest-ending one.
- Lines 72-82: `get_membership_by_id()` performs an exact lookup.
- Lines 88-113: `update_membership()` whitelists four fields, silently discards unsupported keys, returns `None` when no allowed data remains, executes a bulk update, and returns the affected-row count.

## Risks
The active query uses `date.today()` directly rather than the project’s `current_date()` utility, making clock injection inconsistent. A membership can have `active=True` but still be out of date. Unsupported update fields are silently ignored, unlike the booking repository. There is no validation that the customer exists before creation beyond the database foreign key.
