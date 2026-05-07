## 2025-05-15 - Native MongoDB Counts and Projections
**Learning:** In-memory O(N) processing (e.g., `len(await collection.find({}).to_list(None))`) is a massive bottleneck for performance and memory as the database grows. Native MongoDB operations like `count_documents`, `distinct`, and using projections for only necessary fields (like `user_id`) reduce network and memory overhead by orders of magnitude.
**Action:** Always prefer native aggregation and selection (projections/distinct) over fetching full documents into Python for simple analysis.
