# `tests/test_planner.py`

Covers deterministic planner extraction: availability without invented fields, complete booking missing only phone, cancellation without guessed ID, out-of-domain detection, session isolation/reset, follow-up merge, full tennis-message normalization, date/time formats, and one-field corrections. Assertions inspect intent/tool/entities/missing fields/session state. It is isolated and high-value for the deterministic agent boundary.
