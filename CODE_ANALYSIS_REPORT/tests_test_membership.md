# `tests/test_membership.py`

Tests active membership, unknown customer, invalid/short/empty/None phone values, and discount output. It exercises membership tools/repositories and checks statuses/discounts. Some active/discount assertions are conditional, so they may pass without proving the seeded customer is currently active or receives a discount. It does not test membership expiry transitions or multiple-membership selection deeply.
