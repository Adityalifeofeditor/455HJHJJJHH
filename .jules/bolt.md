## 2025-05-15 - [Native MongoDB Aggregation vs In-Memory O(N) Processing]
**Learning:** Fetching all user documents from MongoDB just to count them or filter them by simple flags (like `is_premium`) is a massive performance anti-pattern. Using native operators like `count_documents`, `distinct`, and `find_one` offloads processing to the database engine and reduces network/memory usage by ~95% for large datasets.
**Action:** Always prefer native database aggregation and lookup operators over fetching and processing data in application memory.
