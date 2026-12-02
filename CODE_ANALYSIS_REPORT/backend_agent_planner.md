# `backend/agent/planner.py`

## Purpose and role
Provides deterministic natural-language parsing, intent classification, entity extraction, context merging, required-field validation, and tool-argument construction. It is the primary planning layer before Ollama.

## Major code groups
- Resource maps and `INTENT_TO_TOOL` connect aliases/types to IDs and intents to registered tools.
- `REQUIRED_FIELDS` and `FIELD_LABELS` drive missing-information responses.
- `_parse_resource`, `_parse_resource_type`, `_parse_date`, `_parse_time`, `_parse_duration`, `_parse_phone`, `_parse_customer_name`, `_parse_booking_id`, `_parse_equipment`, and `_parse_quantity` use regular expressions and aliases.
- `_is_informational_question` and `_split_questions` classify/split policy questions.
- `_detect_intent` applies ordered keyword/rule checks for out-of-domain, booking, cancellation, rescheduling, availability, informational, waitlist, rental, membership, history, status, pricing, and fallback cases.
- `_extract_entities` populates normalized entities and maps booking date/time to `new_date/new_start_time` during rescheduling.
- `_merge_entities` and `_merge_related_context` preserve supplied/session context for follow-ups and explicit corrections.
- `_tool_arguments` maps intent/entity dictionaries to each tool’s expected argument names.
- `plan_message` combines intent, extraction, session state, and required fields into `ready`, `missing_information`, or `out_of_domain` plans.
- `missing_information_response` and `planner_tool_arguments` produce user prompts and dispatch arguments.

## Current behavior
Parsing is deterministic and does not call the LLM. Date parsing supports ISO, dotted/slashed dates, and relative phrases; time parsing supports 12/24-hour forms; duration supports minutes and numeric/word hours. Intent order matters: for example, a message containing booking language is classified before informational checks.

## Risks and edge cases
Regex extraction can misread arbitrary numbers as equipment quantity. Resource aliases are hard-coded and can become stale versus `resources.json`. Informational detection and intent ordering can misclassify mixed requests. `membership_claim` is set when the text contains “member” and may be used to set the discount boolean; actual verification must remain at the tool boundary. Session merge behavior depends on explicit words such as “same” or “actually”. Unknown IDs can pass parsing and fail later. No general language understanding exists beyond the patterns; unmatched requests are delegated or marked out of domain.
