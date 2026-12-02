# `backend/database/seed.py`

## Purpose and role
Loads resource, customer, and booking seed data from `data/` into the Peewee database. It is repeat-safe for existing resource IDs, customer phones, and booking IDs.

## Imports and constants
- Lines 1-3: CSV/JSON/path/date utilities.
- Lines 5-6: database and three ORM models.
- Lines 12-18: `BASE_DIR` resolves the repository root; data-file constants point to JSON/CSV inputs.

## Line-by-line analysis
- Lines 25-27: `load_json()` opens UTF-8 JSON and returns the decoded object.
- Lines 34-50: `validate_resource()` requires identity, display, capacity, price, and opening fields, raising `ValueError` when one is absent.
- Lines 57-74: `validate_booking()` requires booking/resource/date/time/duration/customer/status fields.
- Lines 81-117: `seed_resources()` loads data, validates each item, skips an existing resource ID, builds an `open-close` text value, and inserts a `Resource`.
- Lines 124-174: `seed_customers()` reads CSV rows, trims name/phone, rejects blanks, skips existing phones, generates `CUST###` IDs from row position, and inserts customers.
- Lines 181-263: `seed_bookings()` validates each record, skips existing IDs, resolves customer by phone and resource by ID, parses ISO date and 24-hour start time, adds duration minutes, then creates a booking with `total_price=0`.
- Lines 270-291: `seed_database()` connects, runs all seed operations inside `db.atomic()`, prints status, catches and prints exceptions, and closes the connection.
- Lines 297-298: direct execution starts seeding.

## Data flow and risks
The booking seed depends on customers and resources being inserted first. The transaction provides rollback behavior for database writes, but catching the exception and not re-raising may make automation believe seeding succeeded. The booking parser accepts only `%Y-%m-%d` and `%H:%M`. Seeded booking prices are forced to zero, which may be intentional fixture behavior but is not a calculated production price. Customer IDs based on CSV row numbers can change if rows are reordered.
