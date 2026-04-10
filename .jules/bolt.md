## 2025-04-10 - Optimized User Database Operations
**Learning:** Benchmarks demonstrate that native MongoDB operations (`count_documents`, `distinct`) are significantly faster and more memory-efficient than fetching full collections into Python lists using `to_list(length=None)`. Loading thousands of documents into memory to perform a simple count or field extraction is a major bottleneck.
**Action:** Always prefer native MongoDB aggregation or projection-based queries over full-document retrieval for statistics and bulk operations.
