# `backend/database/repositories/equipment_repository.py`

## Purpose and role
Provides equipment lookup/listing and equipment-rental persistence queries.

## Line-by-line analysis
- Lines 1-4: imports `Equipment` and `EquipmentRental`.
- Lines 11-19: `get_equipment_by_id()` selects one equipment row.
- Lines 25-34: `get_all_equipment()` returns all equipment ordered by name.
- Lines 40-61: `create_rental()` inserts a rental linked to booking/equipment IDs, quantity, prices, and active status.
- Lines 67-78: `get_equipment_rentals()` returns active rentals for one equipment ID.
- Lines 84-92: `get_rental_by_id()` performs an exact rental lookup.
- Lines 98-106: `get_booking_rentals()` returns every rental for one booking.

## Risks
`create_rental()` does not verify booking/equipment existence in Python, check quantity, calculate price, or decrement inventory. Concurrent callers can overbook equipment unless higher-level code and database transactions enforce capacity. The method trusts caller-supplied price and deposit values.
