# `frontend/streamlit_app.py`

## Purpose and role
Implements the Streamlit chat UI, calls the FastAPI backend, preserves browser session history, supports reset, and renders booking confirmations as a structured card.

## Line-by-line analysis
- Lines 1-4: imports Streamlit, requests, regex, UUID, and datetime.
- Lines 11-13: hard-codes backend URL to `127.0.0.1:8000`.
- Lines 18-23: configures page and initializes message history/session UUID in Streamlit state.
- Lines 29-48: `format_date()` converts ISO date text for display, returning original text on any exception.
- Lines 55-111: `extract_booking_details()` detects `BOOKING CONFIRMED` and uses regex to extract confirmation fields; only booking ID is mandatory.
- Lines 118-151: `display_booking_card()` renders extracted values as Markdown.
- Lines 158-201: replays chat history and displays structured cards for assistant booking responses.
- Lines 208-245: reset button posts `/reset`, clears local history, creates a new UUID, and reruns; handles request failures.
- Lines 252-321: sends user input to `/chat` with session ID, handles success/status errors, displays/stores responses, and handles connection/timeout/general exceptions.

## Risks
The UI trusts formatted natural-language text to extract booking data; malformed or model-generated text can produce partial cards. `st.markdown()` renders user/assistant text, so untrusted Markdown content should be considered for injection/display risks. API URL is not configurable. HTTP status errors discard backend detail. The frontend stores messages in browser session state only, while backend state is separate and in-memory. The 120-second timeout may be shorter than slow model startup/processing in some deployments.
