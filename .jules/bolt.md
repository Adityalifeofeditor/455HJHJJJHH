## 2025-05-15 - Optimizing MongoDB User Operations
**Learning:** In-memory O(N) checks for user existence (e.g., `if user in await get_users()`) and O(N) counting (e.g., `len(await get_all_users())`) are massive bottlenecks as the database grows. Native MongoDB operations like `find_one`, `update_one` with `upsert=True`, and `count_documents` offload processing to the database engine and reduce data transfer by ~95% for large datasets.
**Action:** Always use native MongoDB query operators and projections instead of fetching full documents or lists for existence checks and aggregations.
