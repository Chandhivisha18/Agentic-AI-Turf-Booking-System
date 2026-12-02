# `backend/tools/equipment_rental.py`

## Purpose and role
Validates and creates equipment rentals attached to confirmed bookings, including quantity availability and refundable deposits.

## Flow
- `_generate_rental_id()` returns `ER1001` when `ER1000` is absent; otherwise uses a second-resolution timestamp.
- `validate_quantity()` rejects booleans, non-integers, and non-positive quantities.
- `check_equipment_availability()` validates equipment/booking/status, sums overlapping active rentals across confirmed bookings, and compares requested quantity with inventory.
- `calculate_rental_price()` multiplies rental price and deposit by quantity using Decimal.
- `rent_equipment()` returns structured errors, checks availability and price, creates the rental in `db.atomic()`, and returns confirmation.

## Risks
The ID generator can collide for two rentals in the same second and its first-ID logic is based on a magic lookup for `ER1000`. Availability checking and insertion are separated; the transaction does not repeat the capacity check under lock, allowing races. Same-booking rentals are added to reserved quantity, so repeated rental requests can reject themselves once quantity exceeds remaining capacity, but no explicit duplicate-rental policy exists. Rental cancellation/refund flow is absent.
