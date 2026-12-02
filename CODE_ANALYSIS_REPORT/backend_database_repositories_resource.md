# `backend/database/repositories/resource_repository.py`

## Purpose and role
Provides read operations for turf/resources used by availability and booking tools.

## Line-by-line analysis
- Line 1: imports the ORM model.
- Lines 4-10: `get_resource_by_id()` performs an exact lookup and returns either a model or `None`.
- Lines 16-21: `get_all_resources()` converts a Peewee select query to a list.
- Lines 27-34: `get_resources_by_type()` filters exact `Resource.type` equality.
- Lines 40-48: `get_resource_opening_hours()` first resolves a resource, returns `None` when absent, otherwise returns the denormalized `opening_hours` string.

## Risks
Type matching is case-sensitive unless the database collation changes it. Opening hours are returned as text and must be parsed/validated by callers. There are no create/update methods, so resource administration is handled elsewhere or manually.
