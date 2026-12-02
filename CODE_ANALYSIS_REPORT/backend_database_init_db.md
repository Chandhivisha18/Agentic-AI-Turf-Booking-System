# `backend/database/init_db.py`

## Purpose and role
Provides the broad table initialization path for all seven ORM models.

## Imports and dependencies
Imports `db` and `Customer`, `Membership`, `Resource`, `Booking`, `PeakHourWaitlist`, `Equipment`, and `EquipmentRental`.

## Line-by-line analysis
- Lines 1-12: import database and model dependencies.
- Lines 15-30: `initialize_tables()` connects with `reuse_if_open=True`, creates every listed table with `safe=True`, and closes the connection.
- Lines 33-35: when executed as a script, calls the initializer and prints a success message.

## Risks
The function closes the global connection after creation, which is suitable for a script but should not be called during a live request while other code expects the connection to remain open. `safe=True` avoids existing-table errors but does not migrate schemas. Errors are not caught here, so startup failures propagate.
