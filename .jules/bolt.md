## 2025-05-14 - MongoDB "Fetch-All" Anti-Pattern
**Learning:** In this codebase, some database modules (like `usersdb.py`) used a pattern of fetching the entire collection into memory to perform simple existence checks or filtering. This creates O(N) network and memory overhead that scales poorly.
**Action:** Always use native MongoDB operations like `find_one` for existence checks, `distinct` for fetching specific fields, and `upsert=True` for atomic "check-and-insert" operations.
