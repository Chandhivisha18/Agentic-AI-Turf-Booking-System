# `tests/test_missing_information.py`

Pure planner tests verify incomplete badminton booking requests report phone/date/time/duration, cancellation asks only for booking ID, and a complete booking is ready. Assertions inspect status, tool, missing fields, and exact human-readable prompts. It is isolated and directly protects against invented entities, but does not validate final Pydantic/business errors.
