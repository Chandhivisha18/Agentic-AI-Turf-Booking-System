# `backend/rag/embeddings.py`

## Purpose and role
Loads the Sentence Transformers model `all-MiniLM-L6-v2` and converts text lists into numerical embeddings for ingestion and retrieval.

## Line-by-line analysis
- Line 1: imports `SentenceTransformer`.
- Lines 6-10: prints a loading message and initializes the global embedding model at import time.
- Lines 17-24: `generate_embeddings(texts)` calls `model.encode(..., convert_to_numpy=True)` and returns a NumPy array.

## Risks
Importing any RAG module downloads/loads a model and can be slow or fail without model/cache/network access. There is no device, batch-size, normalization, or error configuration. Model choice must remain the same for stored and query embeddings. Printing at import time creates side effects in API startup/tests.
