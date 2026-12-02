# Agent and RAG Flow

## Agent architecture
`run_agent()` first uses deterministic planning. `planner.py` classifies intent, extracts entities with regex/aliases, merges session context, and reports missing required fields. `agent.py` updates `ConversationState`, dispatches validated wrappers, and formats critical results deterministically.

If no deterministic response is returned, `agent.py` sends `SYSTEM_PROMPT` plus user text and generated Pydantic tool definitions to Ollama. The response can contain text or tool calls. Tool calls are normalized, dispatched, and either formatted directly or appended as JSON tool messages for another model turn.

## Tool flow
`tool_schemas.py` defines Pydantic input contracts. `tools.py` maps each schema to a business function and registers 13 tool names. `tool_dispatcher.py` checks the registry, executes the wrapper, logs request/result, and converts exceptions to `{success: false, error}`.

The deterministic planner and wrappers are more authoritative than LLM text for bookings. Membership verification occurs in the booking wrapper when the request claims membership, but pricing/rescheduling still receive an `is_member` boolean from caller/planner paths.

## RAG flow
1. `embeddings.py` loads `all-MiniLM-L6-v2` globally.
2. `ingest.py` reads six named text files using relative paths.
3. It cleans whitespace, extracts `SECTION:` headings, splits into 180-word chunks with 30-word overlap, creates metadata, embeds, and upserts to Chroma.
4. `retriever.py` embeds a question, queries `turf_knowledge`, removes distant results above `1.5`, and deduplicates chunks.
5. `agent.py` maps topic words to expected source documents, filters metadata, handles empty waitlist content, and returns grounded text.

## Deterministic informational path
Explicit informational questions are handled without Ollama. Multi-question splitting and source filtering happen in Python. This reduces hallucination risk but can misclassify mixed requests because keyword ordering and regex rules are hard-coded.

## LLM interaction risks
- Fixed model and no timeout/retry/configuration.
- No loop cap on repeated tool calls.
- Prompt, Python rules, and knowledge text duplicate policy.
- RAG paths depend on current working directory.
- Model/context/tool logs may contain phone numbers, names, or policy text.
- Empty waitlist source means filename registration is not equivalent to supported knowledge.
