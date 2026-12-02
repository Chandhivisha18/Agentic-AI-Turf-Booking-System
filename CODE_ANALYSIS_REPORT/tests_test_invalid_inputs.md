# `tests/test_invalid_inputs.py`

Exercises invalid date/time/zero duration, unknown booking, health endpoint, blank chat message, and controlled backend exception behavior. Assertions check exceptions, HTTP 200/422/503 responses, and that tracebacks are not exposed. It imports the router but does not use it and relies on module-global application/client initialization.
