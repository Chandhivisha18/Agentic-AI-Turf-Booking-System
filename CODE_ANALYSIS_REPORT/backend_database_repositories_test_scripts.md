# Repository test scripts

## `backend/database/repositories/test_booking_repository.py`

This executable script imports `BookingRepository`, looks up hard-coded booking `BKG1001`, prints its fields when found, then prints that customer’s and resource’s bookings. The second and third sections guard against a missing initial booking by using empty lists. It is a manual diagnostic script rather than a pytest test: there are no assertions, fixtures, cleanup, or database setup. It requires the configured database and seed data.

## `backend/database/repositories/test_customer_repository.py`

This script calls `CustomerRepository.get_customer_by_phone("9876543210")` and `get_customer_by_id("CUST001")`, printing selected fields or “Customer not found”. It verifies behavior only by visual output and uses hard-coded data. It does not close/manage a database connection directly and is not isolated.

## `backend/database/repositories/test_resource_repository.py`

This script exercises resource lookup for `FT1`, all-resource listing, exact type lookup for `badminton`, and opening-hours retrieval. It prints results without assertions and depends on live seed state. These files should not be confused with pytest modules: their names begin with `test_`, but they are located under a repository package and execute top-level code when imported or run.

## Risks and learning points
Manual scripts are useful smoke diagnostics but are not repeatable automated tests. Hard-coded IDs can become invalid as seed data changes, and import-time execution can create side effects in test discovery depending on pytest configuration.
