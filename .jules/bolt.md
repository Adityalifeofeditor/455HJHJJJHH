## 2025-05-15 - [MongoDB Optimization: Native Operations vs Python Memory]
**Learning:** Fetching all documents using `to_list(length=None)` just to count them or check existence is a major performance anti-pattern. MongoDB native operations like `count_documents()`, `distinct()`, and `find_one()` are significantly faster (O(1) or O(log N) vs O(N)) and prevent Out-Of-Memory (OOM) errors in large datasets.
**Action:** Always prefer native MongoDB aggregation and query operators over Python-side processing for statistics and existence checks.
