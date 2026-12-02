# `backend/agent/tool_dispatcher.py`

## Purpose and role
Looks up a registered tool by name, logs the request/result, executes it, and converts unexpected exceptions into a structured failure.

## Line-by-line analysis
- Line 1: imports the registry.
- Lines 7-11: prints tool name and arguments.
- Lines 16-22: returns `success=False` for unknown names.
- Lines 27-41: invokes the wrapper inside `try`, prints its result, and catches every `Exception` into an error dictionary.

## Risks
Printing arbitrary arguments/results may expose phone numbers, names, booking data, or internal errors. Catching all exceptions prevents tracebacks reaching the caller but can hide programming defects and returns raw exception text. There is no authorization, timeout, rate limit, or per-tool policy at this boundary.
