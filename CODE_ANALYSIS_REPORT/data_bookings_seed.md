# `data/bookings_seed.json`

## Purpose and role
Provides five initial booking rows for database seeding. Records include booking ID/resource/date/start/duration/customer identity/status/created timestamp.

## Contents and flow
`seed.py` validates required fields, resolves customer by phone/resource by ID, parses ISO date and 24-hour time, computes end time from `duration_mins`, and persists the row with `total_price=0`. The five records cover confirmed and cancelled bookings across badminton, football, tennis, and multipurpose resources.

## Risks
`created_at` is required in the data but ignored by the seed loader. `customer_name` is validated for presence but not compared with the CSV customer name. Seed prices are discarded. The fixed September 2026 occupancy drives many tests, so changing dates/statuses changes test behavior.
