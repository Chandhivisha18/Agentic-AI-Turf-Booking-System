# `data/knowledge_base/waitlist_priority.txt`

## Current behavior
The file exists but is empty. There are no lines, sections, policy statements, or retrieval chunks to explain.

## Runtime consequence
The ingestion script explicitly skips empty files. The agent has a guard that returns an unavailable-information message for waitlist policy questions. Actual allocation logic remains in `backend/database/repositories/waitlist_repository.py` and `backend/tools/waitlist.py`.

## Risk
An intern or user may assume the RAG system can answer waitlist-priority questions because the filename is registered; it cannot until approved content is added and ingested.
