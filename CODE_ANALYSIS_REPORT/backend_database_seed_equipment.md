# `backend/database/seed_equipment.py`

## Purpose and role
Seeds five equipment records into the `equipment` table.

## Line-by-line analysis
- Lines 1-2: import the database and `Equipment` model.
- Lines 5-48: `equipment_data` defines IDs, names, types, quantities, rental prices, deposits, and availability values.
- Lines 51-68: `seed_equipment()` connects and calls `Equipment.get_or_create()` for each item, using the item fields as defaults. Existing IDs are left unchanged.
- Line 70: prints success.
- Lines 73-74: direct execution starts the seed function.

## Risks
The connection is never explicitly closed. `get_or_create()` protects against duplicate IDs but does not update changed seed values, so it is not a synchronization mechanism. There is no transaction or exception cleanup around the whole loop. Quantity availability is static here; concurrent rentals require additional atomic inventory handling.
