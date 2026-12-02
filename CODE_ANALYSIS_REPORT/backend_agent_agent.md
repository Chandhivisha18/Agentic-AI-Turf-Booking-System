# `backend/agent/agent.py`

## Purpose and role
Orchestrates deterministic planning, session updates, business-tool dispatch, deterministic response formatting, knowledge-base answers, and the Ollama tool-calling fallback.

## Imports and major helpers
Imports JSON/logging/date utilities, Ollama `chat`, system prompt, dispatcher, registry, planner/session, RAG retriever, and `Resource`. `get_tool_definitions()` converts each registered Pydantic model into Ollama function metadata. `detect_membership()` extracts explicit member/non-member wording. `normalize_tool_arguments()` parses JSON-string arguments and overrides `is_member` from the user message. Formatting helpers create booking, reschedule, cancellation, history, availability, and tool-failure responses.

## Deterministic information flow
`run_agent()` gets session state, handles narrow memory questions, calls `plan_message`, stores the plan, returns out-of-domain/missing-field/informational responses when applicable, and executes planned tools for non-RAG operations. `_remember_tool_result()` stores the last booking ID and booking entities after a successful booking.

## RAG information flow
`format_informational_answers()` maps topic keywords to expected source files, handles an empty waitlist policy document specially, calls `search_knowledge_base`, filters metadata to expected sources, deduplicates chunks, and returns retrieved text with a source label. It contains a special membership/equipment discount response when matching chunks exist.

## Ollama fallback flow
When deterministic execution does not return a response, it builds system/user messages and tool definitions. It repeatedly calls Ollama, appends the assistant message, returns assistant text if there are no tool calls, otherwise normalizes each tool call, dispatches it, immediately returns deterministic responses for critical tools, or appends JSON tool results back to the conversation.

## Risks and edge cases
- `run_agent()` uses a global in-process session store, so state is not durable or multi-worker safe.
- `normalize_tool_arguments()` overrides model membership arguments from simple keyword detection, but explicit non-member wording is only recognized in a limited phrase set.
- The Ollama loop has no iteration cap; a model repeatedly requesting tools could loop indefinitely.
- Tool-call responses assume Ollama response objects expose `.message` and `.tool_calls` in the expected shape.
- Tool failures are sent back to the model for non-deterministic tools, while critical deterministic failures may be formatted directly; this split must stay consistent.
- `format_informational_answers()` uses `Path("data/knowledge_base")`, which depends on the process working directory rather than the module/repository location.
- Logging/printing tool arguments and retrieved context may expose personal data or policy text.
- The response formatter uses float conversion for monetary output.
- Resource-name fallback performs a database query during formatting and may fail if database connectivity is unavailable.

## Concepts for an intern
This file demonstrates a hybrid agent: deterministic routing handles known domain operations, while an LLM is used for flexible tool selection and natural-language generation. Pydantic schemas constrain tool arguments; the Python business functions remain the actual source of booking truth. Session state is application memory, not model training or durable customer memory.
