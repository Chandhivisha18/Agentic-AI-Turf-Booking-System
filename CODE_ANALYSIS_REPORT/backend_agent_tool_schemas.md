# `backend/agent/tool_schemas.py`

## Purpose and role
Defines Pydantic input models used by agent tools and exposed to Ollama as JSON schemas.

## Line-by-line analysis
- Line 1: imports `BaseModel` and `Field`.
- Lines 6-35: `CheckAvailabilityInput` requires date/time/duration and permits optional resource type, resource ID, and excluded booking.
- Lines 41-65: `CalculatePriceInput` requires resource/date/time/duration and defaults `is_member=False`.
- Lines 71-99: `BookSlotInput` adds phone/name and booking fields.
- Lines 105-111 and 117-123: booking status and cancellation require booking ID.
- Lines 129-147: rescheduling requires booking ID/new date/new time and has member flag.
- Lines 153-158: customer history requires phone.
- Lines 164-169: membership requires phone.
- Lines 175-186: equipment rental requires booking/equipment/quantity.
- Lines 192-247: waitlist registration/status/allocation models.
- Lines 253-265: knowledge search requires question and defaults top-k to 3.

## Risks and concepts
Pydantic validates shape/types but most domain policy remains in the tools. Phone/date/time strings are not semantically constrained here. `int` fields may coerce some input depending on Pydantic configuration; business validators must still reject invalid values. The member boolean is a potentially dangerous caller/LLM input and requires verification, which booking wrappers partly perform.
