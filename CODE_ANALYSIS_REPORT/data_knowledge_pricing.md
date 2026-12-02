# `data/knowledge_base/pricing_and_payment.md`

## Purpose and role
RAG source for resource rates, peak surcharge, membership discount, duration policies, payment methods, and the formula.

## Content
Lists badminton INR 300/hour, tennis INR 500/hour, football INR 1200/hour, room INR 800/hour; 10% peak surcharge; 15% member discount; football minimum 60 minutes; room minimum two hours; online/cash payment.

## Risks and consistency
The document says member discount applies to all bookings, then separately excludes equipment; code implements facility-only pricing because equipment is separate. Payment methods are documented but there is no payment state/provider integration. Exact final pricing depends on code’s Decimal calculation and caller membership verification.
