## 2025-02-17 - [MongoDB Optimization: Native Counts vs In-Memory filtering]
**Learning:** Fetching all documents from a MongoDB collection to perform counts or filter for IDs in Python is a significant performance bottleneck (O(n) memory and time). Using native MongoDB operations like `count_documents` and `distinct` reduces the overhead to O(1) on the application side and leverages database indexing.
**Action:** Always prefer native MongoDB aggregation or query methods (`count_documents`, `distinct`, `find_one`) over `to_list(length=None)` when the goal is to summarize or check existence.
