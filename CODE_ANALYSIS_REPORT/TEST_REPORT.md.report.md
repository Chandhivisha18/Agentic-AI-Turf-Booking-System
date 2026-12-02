# `TEST_REPORT.md`

## Purpose
Records a previous audit/test run dated 2026-09-15. It claims 164 passed, 10 strict xfailed, and one warning, then lists requirement results, implemented changes, known limitations, bug roots, changed files, and commands.

## Important evidence
It documents fixes for holidays, minimum duration, buffers, cancellation boundary, deterministic planner/session behavior, waitlist tools, informational RAG routing, identity checks, and API error handling. It explicitly says live Ollama tool selection, Streamlit browser/restart behavior, payment processing, and automatic waitlist confirmation were not implemented or verified. It also says `waitlist_priority.txt` is empty.

## Audit caveat
This is historical documentation, not executable proof for this audit. Its claims should be checked against current source and rerun tests before release. It lists code changes that may have occurred before this report and contains duplicated entries in its changed-file list.
