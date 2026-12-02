# `tests/test_equipment_rental.py`

Tests quantity validation, football rental arithmetic for one/two units, equipment availability, unknown equipment, successful rental, unknown booking, and unknown-equipment rental. It exercises rental tools/repositories and model relationships, checking prices/deposits/statuses. Successful rentals are removed, but the suite depends on seeded confirmed booking `BKG1001` and equipment; it does not test concurrent inventory races/refunds.
