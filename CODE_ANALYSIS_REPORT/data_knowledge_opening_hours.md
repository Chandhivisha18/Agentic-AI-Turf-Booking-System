# `data/knowledge_base/opening_hours.md`

## Purpose and role
RAG source for resource opening hours, room use, holiday closures, footwear/food rules, and the ten-minute booking buffer.

## Content
It documents hours matching resources.json, major national holiday closure, non-marking shoes, food restrictions, and a ten-minute buffer after each booking.

## Risks
Specific holiday dates are not listed; runtime enforcement depends on `HOLIDAY_DATES`. The source and availability implementation agree on a ten-minute post-booking buffer, but the source does not define an overnight-slot policy.
