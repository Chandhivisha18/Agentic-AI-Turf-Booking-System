# `backend/database/repositories/booking_repository.py`

## Purpose and role
Centralizes booking reads, insertion, and controlled updates.

## Line-by-line analysis
- Lines 1-5: imports `Booking`, `Customer`, and `Resource` models.
- Lines 12-18: `get_booking_by_id()` returns one booking or `None`.
- Lines 24-42: `create_booking()` accepts all persisted booking fields, resolves customer/resource by IDs, and raises `ValueError` when either is absent.
- Lines 49-58: duplicate booking IDs return the existing record rather than creating another one.
- Lines 64-75: inserts a booking through Peewee with linked model objects.
- Lines 81-94: `get_customer_bookings()` filters by customer and orders by date/start time.
- Lines 100-113: `get_resource_bookings()` does the equivalent for a resource.
- Lines 119-143: `update_booking()` whitelists mutable fields, rejects unknown update keys, executes a bulk update, and returns the refreshed row.
- Lines 147-170: `update_booking_status()` loads a row, returns `None` when absent, mutates status, saves, and returns the model.

## Risks
There is no overlap check, status filter, optimistic lock, or transaction around read-then-create. Duplicate IDs are idempotent only by identifier and can silently ignore changed arguments. `update_booking()` returns `None` for a nonexistent ID but does not explicitly signal that to callers. Status is free-form text. The repository supports persistence, not policy enforcement.
