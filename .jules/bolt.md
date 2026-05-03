## 2025-05-15 - Initial Performance Audit
**Learning:** The application currently relies on inefficient O(N) in-memory processing for database operations. Specifically:
1. `UserDB.get_all_users()` is used for counting and filtering (premium/banned), which fetches full documents and performs list comprehensions in Python.
2. Legacy `usersdb.py` performs in-memory existence checks by fetching all user IDs for every `get_user`, `add_user`, and `del_user` call.
3. Broadcast operations fetch entire user documents when only `user_id` is required.
4. Frequent `is_connected()` pings add unnecessary latency to database operations.

**Action:**
1. Implement native MongoDB `count_documents` and `distinct` operations.
2. Use server-side atomic updates (`upsert=True`) to eliminate race conditions and in-memory checks.
3. Use projections to fetch only required fields (e.g., `user_id`).
4. Reduce diagnostic pings in hot paths.
