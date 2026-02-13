## 2026-02-13 - [Optimized User Database Operations]
**Learning:** Fetching all documents into memory using `to_list(length=None)` for simple counts or existence checks is a massive bottleneck that scales O(N).
**Action:** Always prefer native MongoDB operations like `count_documents`, `distinct`, and `find_one` for O(1) or O(log N) performance. Centralize the `motor` client to utilize connection pooling across modules.
