# `backend/database/create_waitlist_table.py`

## Purpose and role
Diagnostic/creation script specifically for `PeakHourWaitlist`.

## Line-by-line analysis
- Lines 1-2: imports `db` and the waitlist model.
- Lines 5-6: prints the mapped table name and configured database name.
- Lines 8-11: connects and prints the tables currently known to the database.
- Lines 13-16: creates the waitlist table safely.
- Lines 18-20: prints the post-creation table list.
- Line 22: closes the connection.

## Risks
Database name and table names may reveal deployment details in logs. There is no exception handler or `finally` block, so a failure can leave the connection open in the process. It is another partial initialization path rather than a migration system.
