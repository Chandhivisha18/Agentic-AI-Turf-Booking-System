# `data/knowledge_base/equipment_rental.txt`

## Purpose and role
RAG source for equipment prices, football deposit, reservation/arrival rules, return requirements, and damage charges.

## Content
Badminton racket is INR 50/session, shuttlecock INR 20, football INR 100 plus INR 500 refundable deposit, tennis racket INR 100, and tennis balls INR 150 per three-ball can. It allows advance reservation while booking and arrival rental subject to availability.

## Risks and consistency
The document supports advance reservation conceptually, while the implementation rents equipment only after a booking exists and does not attach rental data during booking creation. Replacement-cost and refund behavior are policy statements without corresponding workflows.
