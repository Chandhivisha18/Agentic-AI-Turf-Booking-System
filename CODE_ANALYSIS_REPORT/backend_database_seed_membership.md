# `backend/database/seed_membership.py`

## Purpose and role
Seeds one membership record for customer `CUST001`.

## Line-by-line analysis
- Line 1: imports `date` for literal membership dates.
- Lines 3-4: import the database and `Membership` model.
- Lines 7-20: `seed_membership()` connects and calls `Membership.get_or_create()` with ID `MEM1001`; defaults associate it with `CUST001`, Premium type, 2026 date bounds, and active status.
- Line 22: prints success.
- Lines 25-26: runs the seed function as a script.

## Risks
The function does not close the database connection. It assumes `CUST001` exists and does not catch a missing foreign key/customer error. `get_or_create()` avoids duplicate membership IDs but will not refresh changed defaults. Dates are hard-coded to 2026, so this seed becomes stale after that period unless active-status semantics are recalculated elsewhere.
