# `tests/test_pricing.py`

Tests weekday rates for football/badminton/tennis, peak surcharge boundaries, weekend surcharge, member discount, combined surcharge/discount, multi-hour duration, invalid resource/date/time/duration/negative duration, and invalid member-type input. It directly exercises Decimal pricing and policy helpers. Fixed calendar dates encode weekday/weekend assumptions; it does not test customer membership verification.
