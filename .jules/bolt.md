## 2025-04-03 - [Optimizing O(n) MongoDB fetching]
**Learning:** Fetching an entire MongoDB collection into memory just to check for existence or count items is a massive performance bottleneck. Native MongoDB operations like `distinct`, `find_one`, and `count_documents` are significantly faster and more memory-efficient.
**Action:** Always prefer native MongoDB queries over in-memory list operations. Use `upsert=True` to combine existence checks and insertions into a single atomic operation.
