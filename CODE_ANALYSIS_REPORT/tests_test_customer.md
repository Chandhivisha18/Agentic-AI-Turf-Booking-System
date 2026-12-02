# `tests/test_customer.py`

Covers phone validation, customer lookup, phone/name normalization, normalized booking success, mismatched names, unknown phones, and booking history. It exercises customer tools, planner extraction, agent booking wrapper, and `Booking`. Assertions check normalized values/status/errors/history; a successful booking is deleted manually. It does not test privacy/authorization around viewing another customer’s history.
