## 2025-05-15 - Native MongoDB Operations vs In-memory processing
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prioritize server-side aggregation and targeted queries over fetching large collections into application memory.
