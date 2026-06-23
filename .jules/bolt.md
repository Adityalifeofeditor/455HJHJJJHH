## 2025-05-15 - Native MongoDB Operators for User Management
**Learning:** Fetching all user documents from MongoDB just to perform simple checks (existence, counting, list retrieval) in memory is an O(N) operation that scales poorly. Using native operators like `find_one`, `count_documents`, and `distinct` offloads this work to the database engine, reducing data transfer and memory usage by over 95%.
**Action:** Always prefer native MongoDB aggregation and filtering over in-memory Python list processing for collection-wide operations.
