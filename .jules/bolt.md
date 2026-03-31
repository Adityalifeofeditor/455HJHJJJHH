## 2025-05-15 - [MongoDB Optimization]
**Learning:** Fetching full documents via `to_list(length=None)` just to count users or retrieve IDs is a major performance bottleneck in this codebase. Replacing these with native MongoDB `count_documents` and `distinct` operations significantly reduces memory and network overhead.
**Action:** Always use native MongoDB aggregations/queries for statistics or projection when full document data is not required.
