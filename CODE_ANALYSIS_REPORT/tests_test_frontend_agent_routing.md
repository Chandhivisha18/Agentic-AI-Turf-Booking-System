# `tests/test_frontend_agent_routing.py`

Tests agent/planner routing for repeated badminton context, switching to football without context leakage, invalid resource rejection, member-booking phrasing, informational membership intent, relative dates, broad informational requests, and resource-specific minimum-duration validation. Assertions inspect dispatched arguments/plans/errors/responses. It uses the global session store and sometimes clears sessions; live database state can still affect tool paths.
