## 2025-03-14 - Native MongoDB Optimization
**Learning:** In a Telegram bot context with potentially thousands of users, fetching all user documents via `to_list(length=None)` just to perform counts or extract IDs is a major performance anti-pattern. Native MongoDB operations like `count_documents` and `distinct` are significantly faster and more memory-efficient as they offload computation to the database and minimize data transfer.
**Action:** Always prefer native MongoDB aggregation and query methods over Python-side list manipulations when dealing with large collections.
