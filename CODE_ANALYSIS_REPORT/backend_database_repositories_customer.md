# `backend/database/repositories/customer_repository.py`

## Purpose and role
Encapsulates customer lookup and creation queries.

## Line-by-line analysis
- Lines 1-3: imports regex and `Customer`.
- Lines 6-7: defines `CustomerRepository` as a stateless namespace.
- Lines 13-24: `get_customer_by_phone()` returns `None` for `None`, strips non-digits, removes a leading `91` from a 12-digit Indian number, then queries the unique phone field.
- Lines 30-35: `get_customer_by_id()` performs an exact primary-key lookup.
- Lines 41-55: `create_customer()` checks phone uniqueness manually and returns the existing row; otherwise inserts the requested ID/name/phone.

## Risks and concepts
Phone normalization is applied on lookup but not in `create_customer()`, so formatted or country-prefixed values can be stored inconsistently. A race between the existence check and insert can still hit the unique constraint. The method silently returns an existing customer even if the supplied name differs; identity verification must happen at a higher layer.
