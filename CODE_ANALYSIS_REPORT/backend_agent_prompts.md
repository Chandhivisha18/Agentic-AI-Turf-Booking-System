# `backend/agent/prompts.py`

## Purpose and role
Defines the large `SYSTEM_PROMPT` supplied to Ollama. It specifies available capabilities, tool-use policy, safe failure behavior, response formats, knowledge-base restrictions, membership/equipment rules, waitlist priority, and booking-history rules.

## Structure
The prompt is one triple-quoted string containing sections for tool usage, general safety, knowledge-base grounding, tool-result handling, booking/status/reschedule/cancellation/availability/pricing/equipment/membership/waitlist/history formatting, and a final response principle.

## Runtime interaction
`backend/agent/agent.py` sends this prompt as the system message when deterministic planning does not return a response. Tool definitions separately expose Pydantic schemas. The prompt itself does not enforce behavior; enforcement depends on the model and deterministic wrappers.

## Risks
The prompt duplicates business policy also implemented in Python and text files, creating drift risk. It includes fixed prices/benefits that must remain synchronized with the knowledge base and code. A long prompt increases token cost. The code’s deterministic response formatters can override the prompt for critical operations, which is safer but means prompt behavior is not the only source of truth. The prompt contains a duplicate/contradictory equipment wording around using exact retrieved prices, worth reviewing when policies change.
