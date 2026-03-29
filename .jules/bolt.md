## 2025-03-29 - MongoDB O(N) Anti-Pattern
**Learning:** The legacy database modules in this codebase (`usersdb.py`, `user_db.py`) frequently fetch entire collections into memory using `find({}).to_list(length=None)` or similar patterns just to perform simple operations like counting users, checking existence, or retrieving a list of IDs. This results in $O(N)$ time complexity and high memory usage, which is a major performance bottleneck as the user base grows.

**Action:** Replace in-memory list operations with native MongoDB operations:
- Use `count_documents({})` for counting.
- Use `find_one({"user_id": user_id})` for $O(1)$ existence checks.
- Use `distinct("user_id")` for efficient retrieval of unique ID lists.
- Use `update_one` with `upsert=True` for atomic "add if not exists" logic.
