# `backend/database/create_tables.py`

## Purpose and role
A narrower, older-looking table creation script for only `Customer`, `Resource`, and `Booking`.

## Line-by-line analysis
- Lines 1-2: imports the global database and three models.
- Lines 7-24: `create_tables()` connects, creates the three tables safely, prints success, catches any exception, prints it, and closes the connection in `finally`.
- Lines 30-32: runs the function when invoked directly.

## Current behavior versus apparent intent
It does not create memberships, waitlists, equipment, or equipment rentals. The separate `init_db.py` is the complete initializer; running this script alone can leave the application schema incomplete.

## Risks
Catching and printing exceptions without re-raising gives a failing script a potentially successful process exit. This can hide deployment failures. It duplicates table-initialization responsibility.
