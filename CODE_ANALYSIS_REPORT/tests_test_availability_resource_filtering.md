# `tests/test_availability_resource_filtering.py`

Tests planner extraction of badminton resource type, football and multipurpose minimum-duration rejection, exclusion of MR1 for badminton requests, and a fully blocked badminton slot. It exercises planner, availability wrapper, and database bookings with fixed dates. Assertions check resource types/errors/empty results. The blocked-slot case depends on both courts being occupied in the expected seeded state.
