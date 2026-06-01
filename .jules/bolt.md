## 2025-05-15 - [O(N) In-memory Lookups to Native MongoDB Queries]
**Learning:** Fetching thousands of documents into memory to perform simple checks (existence, addition, deletion) is a massive bottleneck. Offloading these to native MongoDB operators like `find_one` and `update_one` with `upsert` reduces memory and network overhead by orders of magnitude.
**Action:** Always prefer native database operators over in-memory processing for collection-wide operations.

## 2025-05-15 - [Centralized Connection Pooling]
**Learning:** Fragmented database connection logic prevents efficient connection pooling and leads to redundant overhead.
**Action:** Standardize on a centralized database singleton to ensure consistent performance across modules.
