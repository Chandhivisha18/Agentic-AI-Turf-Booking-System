# `data/knowledge_base/membership.txt`

## Purpose and role
RAG source for membership pricing, discounts, advance windows, priority, purchase locations, ownership, and equipment exclusions.

## Content
Monthly membership is INR 1500; annual is INR 15000; both describe 15% booking discount, peak priority, and seven-day advance booking. Non-members receive three days. Membership is tied to a registered phone and non-transferable; equipment discounts do not apply.

## Risks and consistency
The source says discounts apply to “all bookings”, while code/system prompt narrows this to eligible facility bookings and excludes equipment. The database stores membership dates/active flag but the seed is hard-coded for 2026. Pricing may trust caller-supplied membership unless the wrapper verifies it.
