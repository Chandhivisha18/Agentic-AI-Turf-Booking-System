# `backend/database/models.py`

## 1. Purpose and role
Defines Peewee ORM models for customers, memberships, resources, bookings, waitlist entries, equipment, and equipment rentals. These classes map Python attributes to database tables and provide the central domain data model.

## 2. Imports and dependencies
- Line 1: `datetime` supplies the waitlist `created_at` default.
- Lines 3-15: Peewee field/model classes.
- Line 17: imports the global database object from `backend.database.db`.

Repositories and business tools depend on these model classes. `init_db.py` and the table scripts use them to create tables.

## 3. Line-by-line and grouped analysis
- Lines 20-24: `BaseModel` inherits Peewee `Model` and binds all subclasses to `db` through `Meta.database`.
- Lines 30-47: `Customer` uses string primary key `customer_id`, required `name`, and unique `phone`, mapped to `customers`.
- Lines 53-75: `Membership` links to `Customer` with a cascading foreign key, stores type/date range/activity, and maps to `memberships`.
- Lines 81-105: `Resource` stores identifier, display name, type, capacity, decimal hourly rate, and an opening-hours string. It maps to `resources`.
- Lines 111-149: `Booking` links customer and resource with cascading deletes; stores date, start/end times, status, decimal total, and a rescheduled flag. It maps to `bookings`.
- Lines 155-190: `PeakHourWaitlist` links customer/resource, stores requested date/time/duration, membership priority flag, status, and a creation timestamp. It maps to `peak_hour_waitlist`.
- Lines 196-224: `Equipment` stores inventory identity, category, quantity, rental price, refundable deposit, and an availability flag. It maps to `equipment`.
- Lines 230-270: `EquipmentRental` links a booking and equipment item, stores quantity, prices/deposit, and rental status. It maps to `equipment_rentals`.

Changing a field changes ORM mapping and may require a database migration; `create_tables(..., safe=True)` does not migrate existing columns.

## 4. Relationships and execution flow
Customer has memberships and bookings. Resource has bookings. Booking owns equipment rentals. Customer/resource also have waitlist entries. Peewee backrefs expose collections such as `customer.bookings` and `booking.equipment_rentals`.

## 5. Risks and concepts
- Cascading deletes can remove historical bookings, memberships, or rentals when a customer/resource is deleted.
- There are no visible composite uniqueness constraints preventing overlapping bookings.
- `opening_hours` is denormalized text, so validation depends on application code.
- `status`, `type`, and `membership_type` are free-form strings; invalid values are possible.
- Inventory quantity is stored, but this file alone does not model per-time-slot equipment reservations.
- Decimal fields are appropriate for money, but callers must consistently avoid float arithmetic.
