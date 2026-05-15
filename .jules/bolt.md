## 2025-05-15 - [O(N) vs Native MongoDB Operations]
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB aggregation and query operators over fetching full collections for in-memory processing. Use projections to only fetch required fields.
