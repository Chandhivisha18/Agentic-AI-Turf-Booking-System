# `backend/rag/ingest.py`

## Purpose and role
Loads selected knowledge-base text files, cleans and sections them, splits sections into overlapping word chunks, embeds them, and upserts them into ChromaDB.

## Line-by-line analysis
- Lines 1-4: imports OS/regex/Chroma and embedding generation.
- Lines 9-11: uses relative `data/knowledge_base`, `chroma_db`, and collection `turf_knowledge`.
- Lines 18-25: creates a persistent Chroma client/collection at import time.
- Lines 32-36: `clean_text()` normalizes line endings/spaces and removes excessive blank lines.
- Lines 43-70: `split_into_chunks()` creates 180-word chunks with 30-word overlap and prevents an infinite loop at the final chunk.
- Lines 72-96: `extract_sections()` recognizes `SECTION:` headers, preserving section metadata; text without headers becomes `General`.
- Lines 101-174: `ingest_documents()` enumerates six named files, skips missing/empty files, deletes prior chunks by document metadata, sections/chunks content, builds metadata/IDs, embeds all documents, and upserts them.
- Lines 181-184: direct script execution starts ingestion.

## Risks
All paths are relative to the process working directory. Empty `waitlist_priority.txt` is skipped, so no waitlist chunks are stored. `collection.delete(where=...)` occurs before all new chunks are successfully embedded/upserted, so a later failure can erase an existing document’s index. IDs include raw section names, which may contain unsafe/unexpected characters or collisions. There is no explicit collection metadata/versioning, chunk tokenization, or validation that embedding count matches document count.
