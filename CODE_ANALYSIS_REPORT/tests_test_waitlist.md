# `tests/test_waitlist.py`

Checks that the next waitlisted entry for a fixed slot is a member with waiting status, exercising priority selection. It assumes a pre-existing seeded waitlist row and has no fixture/cleanup, so it is sensitive to database contents and does not cover registration, cancellation, duplicate detection, or offer transitions.
