## 2025-05-15 - Native MongoDB Operations
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) are a significant bottleneck and a race condition hazard. Replacing them with native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `distinct` offloads processing to the database engine and reduces data transfer by orders of magnitude.
**Action:** Always prefer native MongoDB aggregation and query operators over fetching documents and processing them in Python.

## 2025-05-15 - User Statistics Optimization
**Learning:** Fetching all user documents just to count them or filter them by a simple boolean flag (like `is_premium`) is extremely inefficient. `count_documents` provides a fast, server-side way to get these metrics.
**Action:** Use `count_documents` for statistics instead of `len(await get_all_users())`.
