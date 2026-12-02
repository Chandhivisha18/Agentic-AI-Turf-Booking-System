# `tests/test_informational_rag.py`

Tests informational intent, multi-question splitting, membership/equipment/cancellation/waitlist answer routing, multi-topic source filtering, and safe behavior for an empty waitlist source. Retrieval is monkeypatched/faked, and dispatch is checked to ensure no booking action occurs. It validates routing/source metadata contracts, not actual SentenceTransformer embeddings or Chroma similarity quality.
