## 2025-05-15 - [Database Optimization: O(N) to O(1)]
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB operations over fetching collections for in-memory processing. Use projections to minimize data transfer when fetching lists.
