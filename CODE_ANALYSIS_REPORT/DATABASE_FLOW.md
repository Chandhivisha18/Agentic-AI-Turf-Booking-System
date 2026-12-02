# Database Flow

## Database configuration
`backend/database/db.py` loads `.env` using `python-dotenv` and constructs a global Peewee `PostgresqlDatabase` from `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and integer `DB_PORT`. Missing/invalid values fail at import time.

## Tables and relationships
- `customers`: primary key `customer_id`, unique phone.
- `memberships`: foreign key to customers, type/date/active fields.
- `resources`: bookable resource identity/type/capacity/rate/opening-hours text.
- `bookings`: foreign keys to customer/resource, date/time/status/price/reschedule flag.
- `peak_hour_waitlist`: customer/resource/date/time/duration/member priority/status/timestamp.
- `equipment`: inventory quantity, rental price, deposit, availability.
- `equipment_rentals`: booking/equipment links, quantity/prices/status.

Customer and resource deletes cascade into related rows. No visible database constraint prevents overlapping bookings, invalid status strings, or negative quantities.

## Initialization paths
- `init_db.py` creates all seven tables.
- `create_tables.py` creates only customer/resource/booking.
- `create_waitlist_table.py` creates only the waitlist table.
- `check_tables.py` prints discovered tables.

These overlapping scripts are operationally ambiguous; `safe=True` creates missing tables but does not migrate existing schemas.

## Repository flow
Repositories wrap Peewee queries. `BookingRepository` resolves foreign keys and whitelists update fields, but overlap/authorization policies live above it. `MembershipRepository` chooses latest-ending active membership. `EquipmentRepository` persists rentals without inventory decrement. `waitlist_repository` orders members before non-members and then by creation timestamp.

## Seed flow
`seed.py` inserts resources, customers, and bookings inside `db.atomic()` with repeat-safe ID/phone checks. `seed_equipment.py` and `seed_membership.py` are separate scripts and do not consistently close connections. Booking seed customer names/created timestamps are not persisted; prices become zero.

## Critical consistency risks
- Availability check and booking insert are separate read/write steps, so concurrent callers can overlap.
- Waitlist offer and cancellation are not one transaction.
- Rental capacity check and rental insert can race.
- Customer CSV row order determines generated customer IDs.
- Membership and booking logic use direct `date.today()` rather than the shared date utility.
