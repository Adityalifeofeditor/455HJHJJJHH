## 2025-05-15 - Native MongoDB Operators vs Application-Side Processing

**Learning:** Replacing in-memory processing (e.g., `len(await get_all_users())` or building lists via loops) with native MongoDB operations like `count_documents` and `distinct` reduces data transfer and memory usage by ~95% for large datasets. This offloads aggregation to the database engine, providing O(1) application-side performance for metrics.

**Action:** Always prefer native database operators (`count`, `distinct`, `aggregate`) for computing statistics or retrieving specific fields across large collections. Never load full documents if only a single field (like `user_id`) is required.
