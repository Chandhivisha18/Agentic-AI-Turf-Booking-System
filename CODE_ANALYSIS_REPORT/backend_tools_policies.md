# `backend/tools/policies.py`

## Purpose and role
Centralizes minimum-duration rules and environment-configured facility holidays used by availability and booking logic.

## Line-by-line analysis
- Lines 1-2: import `os` and `date`.
- Lines 5-8: map `football` to 60 minutes and `indoor` to 120 minutes.
- Lines 11-15: `minimum_duration_for_resource()` lowercases `resource.type` and returns the configured minimum or zero.
- Lines 18-33: `configured_holidays()` reads comma-separated `HOLIDAY_DATES`, trims values, ignores blanks, parses ISO dates, and raises a clear error for invalid values.
- Lines 36-37: `is_facility_holiday()` tests membership in the configured date set.

## Risks
The policy lookup assumes `resource.type` is non-null and uses exact normalized keys. Environment changes alter behavior at runtime. Holiday configuration is not cached or logged, and an invalid variable can break any booking/availability request that reaches it.
