## 2025-05-15 - [O(1) User Existence and Atomic Upserts]
**Learning:** In-memory $O(N)$ checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offload processing to the database engine and reduce data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB aggregation and query operators over fetching full datasets into application memory for simple existence or count checks.
