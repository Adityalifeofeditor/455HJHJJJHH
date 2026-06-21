## 2025-05-15 - Native MongoDB Operator Optimization
**Learning:** Fetching all documents into an in-memory list for existence checks (O(N)) is a major bottleneck as the database grows. Native MongoDB operators like `find_one`, `update_one` with `upsert=True`, and `distinct` offload processing to the database engine and reduce data transfer.
**Action:** Always prefer native MongoDB aggregation and query operators over in-memory Python processing for database collections.
