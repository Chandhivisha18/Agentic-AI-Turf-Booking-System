# `tests/test_rag_coverage.py`

Checks that all six knowledge-base filenames exist, that ingestion source code references them, and that mocked knowledge-tool results preserve document metadata. It exercises file/source plumbing rather than running model embedding, ingestion, or real Chroma retrieval. The empty waitlist file is present but cannot provide content.
