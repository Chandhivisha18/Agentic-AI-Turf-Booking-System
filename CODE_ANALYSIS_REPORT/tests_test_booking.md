# `tests/test_booking.py`

Exercises `book_slot` for successful creation, unknown customer/resource, invalid date/time/duration, negative duration, unavailable slot, outside hours, and member pricing. Assertions inspect returned IDs/fields/prices or expected exceptions. A cleanup helper deletes created bookings. It is valuable for the booking pipeline but depends on live seeded customers/resources and fixed dates; it does not test concurrent duplicate/overlap races.
