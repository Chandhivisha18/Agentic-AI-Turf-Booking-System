# `backend/rag/retriever.py`

## Purpose and role
Embeds a user question, queries ChromaDB, filters/deduplicates results, and returns text plus metadata/distance.

## Line-by-line analysis
- Lines 1-3: imports Chroma and embedding generation.
- Lines 8-14: configures relative persistent path and collection, creating it if absent.
- Lines 21-35: `search_knowledge_base()` rejects non-string/empty questions, embeds the question, and calls `collection.query` with `n_results=top_k`.
- Lines 40-64: extracts first result arrays, skips null documents, normalizes metadata, filters numeric distances above `1.5`, deduplicates by document/section/text, and returns structured chunks.

## Risks
`top_k` is not validated; negative/huge values may produce client errors or excessive work. The distance threshold is embedding-model/metric-dependent and undocumented. An empty collection can return arrays with varying shapes. Relative Chroma paths can point to different databases depending on launch directory. There is no source authorization/versioning, so all indexed text is trusted as answer context.
