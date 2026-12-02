# `tests/test_agent_tool_selection.py`

Verifies the exact required tool names and that registry entries agree with generated definitions. A parametrized group for real natural-language Ollama tool selection is strict `xfail` and deliberately calls `pytest.fail` because no live deterministic selection harness is available. The file therefore proves registry shape but not actual LLM selection.
