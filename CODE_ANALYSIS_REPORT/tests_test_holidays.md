# `tests/test_holidays.py`

Checks holiday policy text exists and verifies availability/booking reject a date configured through patched `HOLIDAY_DATES`. Assertions inspect source text and closure errors. The source-path check is relative to the working directory, and runtime holiday behavior is tested without a complete holiday registry or date-provider abstraction.
