# `tests/test_reschedule.py`

Tests missing booking, cancelled booking, too-late reschedule, successful reschedule with database verification, the one-reschedule-only rule, and rescheduling to the current slot. It exercises `reschedule_booking`, availability exclusion, pricing, and update persistence, with fixtures/helpers cleaning temporary rows. It depends on fixed seeded data and does not test concurrent reschedule races or equipment-rental migration.
