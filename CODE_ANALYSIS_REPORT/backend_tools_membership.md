# `backend/tools/membership.py`

## Purpose and role
Validates phone numbers, checks active membership, retrieves the latest membership, and exposes a 15% discount decision.

## Line-by-line analysis
- Lines 1-8: imports date parsing and customer/membership repositories.
- Lines 15-31: `_validate_phone()` requires exactly ten numeric digits.
- Lines 38-51: `_validate_date()` accepts date objects or ISO strings, although no public function in this file currently calls it.
- Lines 58-126: `check_membership()` resolves customer and active membership, returning status/details and 15% discount metadata for active members.
- Lines 133-211: `get_membership()` returns the customer’s latest-ending membership and independently computes whether it is active today.
- Lines 218-264: `get_membership_discount()` maps the membership result to 15% or 0%.

## Risks
Phone validation here rejects formats accepted by `customer.normalize_phone_number()`, such as `+91` or punctuation. The fixed discount is duplicated in result construction rather than read from membership type/configuration. `_validate_date()` is unused. Membership status is based on both the database boolean and date range, but booking callers may still trust a supplied `is_member` flag unless wrappers verify it.
