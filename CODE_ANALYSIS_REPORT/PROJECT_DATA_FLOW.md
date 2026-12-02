# Project Data Flow

```mermaid
flowchart TD
    U[User message] --> S[Streamlit session UI]
    S -->|POST /chat| A[FastAPI routes]
    A --> G[run_agent]
    G --> P[Deterministic planner]
    P -->|missing fields| R[Clarification response]
    P -->|informational| Q[RAG question routing]
    P -->|operation ready| W[Agent tool wrapper]
    G -->|unresolved fallback| L[Ollama chat/tool calling]
    L --> W
    W --> B[Business tool]
    B --> RP[Repository]
    RP --> DB[(PostgreSQL via Peewee)]
    B --> C[Deterministic result]
    Q --> V[Retriever]
    V --> CH[(ChromaDB)]
    CH --> E[Embedding model]
    C --> A
    R --> A
    A --> S
```

## Booking path
1. Streamlit creates a UUID session and posts message/session ID.
2. `plan_message()` extracts resource/date/time/duration/phone/name.
3. `booking_tool()` validates Pydantic input, resource ID, optional membership claim, phone, and supplied customer name.
4. `book_slot()` validates customer/resource/date/time/duration, holiday, advance window, end date, availability, and price.
5. `BookingRepository.create_booking()` writes a confirmed row inside a Peewee atomic block.
6. The agent formats the returned booking values without sending the critical result back to Ollama.

## Non-booking operations
- Availability queries `ResourceRepository` and confirmed `Booking` rows.
- Price queries resource rate and deterministic policy functions.
- Cancellation updates booking status and may mark a waitlist entry offered.
- Reschedule checks availability excluding the current booking, recalculates price, then updates fields.
- Rental checks booking/equipment/overlap quantities and inserts `EquipmentRental`.
- Waitlist registration resolves phone/customer, stores slot and priority flag; allocation only offers an entry.

## Important boundary
The API catches all agent exceptions and returns a generic 503. This protects clients from tracebacks but hides whether the failure was validation, database, model, or programming related. Authentication/authorization is absent from the flow, so client-controlled session IDs and booking IDs require deployment-level protection.
