## 2025-05-15 - O(N) In-Memory Database Checks
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Use native MongoDB operations (`find_one`, `update_one` with `upsert=True`, `count_documents`) instead of fetching entire collections into memory for membership or count checks.
