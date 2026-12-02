# `tests/test_agent_domain_tools.py`

Exercises agent booking/membership/equipment wrappers. It verifies registered membership lookup, rejects an unverified member claim, rejects a supplied customer-name mismatch, accepts a matching registered name, and returns a controlled not-found result for invalid equipment/booking input. Assertions inspect result flags/messages; successful bookings are cleaned up. Coverage is focused on identity and domain-tool boundaries, not live Ollama selection.
