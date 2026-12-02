# `tests/test_waitlist_agent_tools.py`

Tests seeded-customer waitlist status, rejection for an unknown customer, and allocation for an empty slot returning no eligible entry without creating a booking. It exercises agent-facing waitlist wrappers and checks statuses/entries. It depends on seeded database state and does not prove member priority with newly created competing entries.
