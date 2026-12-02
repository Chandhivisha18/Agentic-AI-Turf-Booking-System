# Turf/Facility Booking — Seed Datasets

These files seed the data your agent's tools will read from and write to.

## Files

- **resources.json** — the 5 bookable resources (courts/turf/room), each with type,
  capacity, hourly rate, and opening hours. Backs `check_availability`.
- **bookings_seed.json** — 5 sample bookings (mix of `confirmed` and `cancelled`) so you
  can test conflict detection, cancellation-window logic, and status lookups without
  starting from an empty table. Backs `book_slot`, `get_booking_status`, `cancel_booking`.
- **customers.csv** — 7 sample customers with phone numbers, for testing phone-based
  booking lookups and validating phone number format.
- **knowledge_base/** — 5 short FAQ docs (cancellation policy, pricing, opening hours,
  equipment rental, membership) for `search_knowledge_base`. Chunk/embed these for RAG —
  don't just keyword-match; the point of the exercise is grounded retrieval.

## Suggested use

1. Load `resources.json` and `bookings_seed.json` into whatever store you're using
   (SQLite recommended, but in-memory dicts are fine for the prototype phase).
2. Use the seeded bookings to test edge cases directly: e.g. try booking BC1 on
   2026-09-08 at 18:00 (should conflict with BKG1001), or cancel BKG1003 (already
   cancelled — your agent should say so, not silently succeed).
3. Embed the `knowledge_base/` docs for RAG. Ask questions like "can I cancel 1 hour
   before my slot?" or "how much is the football turf on weekends?" and check the
   agent's answer is actually grounded in the doc content (weekend surcharge is in
   pricing_and_payment.txt, not in cancellation_policy.txt).
4. Feel free to add more seed data (more bookings, more customers) as you build out
   the multi-turn conversation flow — this is a starting point, not the full dataset.

## Note on dates

Seed booking dates are set in September 2026, close to "today" at task-build time, so
they read as near-term/testable dates rather than obviously stale ones. Adjust them to
be relative to whenever your interns actually start (e.g. "tomorrow", "next week") if
the seed dates drift into the past.
