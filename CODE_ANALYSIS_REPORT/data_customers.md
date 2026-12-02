# `data/customers.csv`

## Purpose and role
Provides seven customer names, phone numbers, email addresses, and membership-since dates for seed input.

## Current data behavior
The seed loader reads only `customer_name` and `phone`; `email` and `member_since` are not represented in the `Customer` ORM model and are ignored. Customer IDs are generated as `CUST001`, etc., from CSV row order.

## Risks
The file contains personal data and should not be uploaded to public repositories or external AI services without consent/anonymization. CSV schema is not checked explicitly beyond the two fields accessed. Reordering rows changes generated IDs, while bookings and membership seed scripts depend on stable IDs.
