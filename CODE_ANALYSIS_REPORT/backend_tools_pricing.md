# `backend/tools/pricing.py`

## Purpose and role
Calculates resource booking price with duration, peak/weekend surcharge, membership discount, and Decimal rounding.

## Line-by-line analysis
- Lines 1-2: imports date/time parsing and Decimal rounding.
- Lines 5-11: imports resource lookup and minimum-duration policy.
- Lines 16-17: defines 10% surcharge and 15% discount constants.
- Lines 24-70: validates date, start time, positive integer duration, and boolean member status.
- Lines 78-107: `_is_peak_period()` treats all weekends as peak and weekdays from 18:00 inclusive to 21:00 exclusive as peak.
- Lines 114-177: `calculate_price()` validates inputs, loads resource, enforces minimum duration, computes decimal hours and base price, applies surcharge and membership discount.
- Lines 185-209: rounds money values to two decimals using `ROUND_HALF_UP` and returns detailed values.

## Risks and defects
The file contains duplicated `try/except` blocks after both `_validate_date()` and `_validate_start_time()` already return or raise. Those later blocks are unreachable. The result stores `start_time` using the original input rather than the parsed time, so a time object or alternate representation may not be JSON-friendly. Pricing trusts the caller’s `is_member` flag and does not verify membership. It does not itself enforce holidays/opening hours. The returned floats are presentation values and should not be reused for financial persistence.
