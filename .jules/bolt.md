## 2025-02-11 - [MongoDB Optimization: count_documents and distinct]
**Learning:** Fetching all documents into memory using `to_list(length=None)` just to count them or get IDs is a massive bottleneck that scales poorly. Native MongoDB operations like `count_documents` and `distinct` are significantly faster and more memory-efficient.
**Action:** Always prefer native MongoDB aggregation or specific methods (`count_documents`, `distinct`, `find_one`) for statistics and existence checks instead of fetching full document lists.
