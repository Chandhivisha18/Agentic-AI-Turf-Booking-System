# `tests/test_out_of_domain.py`

Sends an unrelated FIFA question to `run_agent` and asserts the exact deterministic turf-support fallback. It verifies unsupported requests do not require Ollama or tool execution when classification happens early. Coverage is narrow: only one out-of-domain example is tested.
