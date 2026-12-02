# `tests/test_frontend_integration.py`

Contains two strict expected-failure tests for Streamlit-to-FastAPI-agent flow and restart persistence. Both deliberately fail because a browser/running Streamlit harness is unavailable. They document desired integration coverage but currently do not verify UI behavior, restart persistence, Ollama recovery, or database/UI consistency.
