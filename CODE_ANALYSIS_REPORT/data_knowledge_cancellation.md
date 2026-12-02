# `data/knowledge_base/cancellation_policy.txt`

## Purpose and role
Policy source for RAG answers about cancellation, rescheduling, no-shows, refunds, and the two-hour boundary.

## Content
Sections define free cancellation at least two hours before start, late/non-refundable cancellation within two hours, one reschedule subject to availability and the same cutoff, no-show treatment, refund timing, and pseudo-code decision logic.

## Risks and consistency
The source says `>= 2 hours`, matching the cancellation condition, but the cancellation error message says “more than 2 hours”. It states eligible cancellations are refundable, while application code changes status only and does not process refunds. RAG answers are text retrieval, not payment execution.
