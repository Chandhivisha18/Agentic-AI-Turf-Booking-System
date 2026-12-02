# `backend/database/check_tables.py`

## Purpose and role
Small diagnostic script that connects to the configured database and prints the tables visible to Peewee.

## Line-by-line analysis
- Line 1: imports the global database object.
- Line 4: connects, reusing an existing connection if present.
- Line 6: reads table names using `db.get_tables()`.
- Lines 8-11: prints the database identifier and each table.
- Line 13: closes the connection.

## Risks
There is no exception handling or guaranteed cleanup if connection or inspection fails. The script prints database metadata, so it should be used carefully in shared logs.
