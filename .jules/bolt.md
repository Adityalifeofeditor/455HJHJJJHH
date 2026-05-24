# Bolt's Performance Journal ⚡

## 2025-05-15 - Initial Performance Audit
**Learning:** Found multiple O(N) bottlenecks where the application fetches entire MongoDB collections into Python memory to perform existence checks or simple filtering. This is a significant anti-pattern that leads to high latency and memory pressure as the database grows. Specifically, `MUSIC/core/mongo/usersdb.py` fetches all user IDs for every `get_user` and `add_user` call.

**Action:** Replace in-memory processing with native MongoDB operations (e.g., `find_one`, `count_documents`, `upsert`). Use projections to minimize data transfer when full documents are not required.
