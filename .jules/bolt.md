## 2025-04-09 - Native MongoDB Optimization in Legacy Modules
**Learning:** Native MongoDB operations like `distinct` and `find_one` are significantly more efficient than fetching full collections into Python lists for in-memory membership checks or ID retrieval. This reduces both memory overhead and network latency, transforming $O(n)$ operations into $O(1)$ or optimized database-side executions.
**Action:** Replace all instances of `await collection.find({}).to_list(None)` used for membership checks with `find_one` or `distinct`.
