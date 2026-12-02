# `data/resources.json`

## Purpose and role
Defines the five bookable resources consumed by `backend/database/seed.py`.

## Contents
- `BC1`, `BC2`: badminton courts, capacity 4, INR 300/hour, 06:00-22:00.
- `FT1`: football turf, capacity 14, INR 1200/hour, 06:00-23:00.
- `TC1`: tennis court, capacity 4, INR 500/hour, 06:00-21:00.
- `MR1`: indoor multipurpose room, capacity 20, INR 800/hour, 08:00-20:00.

Each record contains `resource_id`, `name`, `type`, `capacity`, `hourly_rate`, `open_time`, and `close_time`. The seed script converts the two time fields into one ORM `opening_hours` string.

## Risks
There is no JSON schema or validation for numeric ranges/time ordering. IDs and types must stay synchronized with planner aliases and tool schemas. The file stores no active/disabled flag, holiday schedule, or resource-specific minimum duration; those are maintained elsewhere.
