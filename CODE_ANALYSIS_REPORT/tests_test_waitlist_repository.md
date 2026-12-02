# `tests/test_waitlist_repository.py`

Repository-level tests cover adding a member, rejecting duplicate same-slot entries, member-over-nonmember priority, FIFO ordering within priority, cancellation persistence, and rejecting a second cancellation. A fixture locates seeded customers/resources and removes matching entries before each test; created rows are cleaned in `finally` blocks. The fixture’s deletion of matching pre-existing rows is potentially destructive to shared test data, and all tests require live seeded database entities.
