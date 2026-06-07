## 2025-05-15 - [Efficient Server-Side Aggregation]
**Learning:** Fetching all user documents from MongoDB just to count them or filter them by simple flags (like `is_premium`) is extremely inefficient as the dataset grows. It consumes unnecessary network bandwidth and memory.
**Action:** Always prefer native MongoDB aggregation or helper methods like `count_documents` and `distinct` to offload processing to the database engine and reduce data transfer.
