# Empty schema modules

The following files were inspected and are empty:

- `backend/schemas/agent.py`
- `backend/schemas/booking.py`
- `backend/schemas/customer.py`
- `backend/schemas/equipment.py`
- `backend/schemas/membership.py`
- `backend/schemas/reschedule.py`

## Current behavior
Each file has no imports, classes, functions, validators, or executable statements. They do not currently provide Pydantic/FastAPI request or response models.

## Role and dependency implication
The filenames suggest an intended schema layer, but the current API and tools cannot obtain validation from these modules unless they define models elsewhere. A report for each path is represented by this grouped report because all six contain zero lines; the inventory records each path separately.

## Learning point
An empty module can still be importable, but importing a named class from it would fail. The report must distinguish intended architecture from implemented behavior.
