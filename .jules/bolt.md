## 2025-02-25 - MongoDB Query Optimization
**Learning:** Fetching all documents into Python memory for simple existence checks or list retrieval is a major O(N) bottleneck that can be easily avoided using native MongoDB operators like `distinct()`, `find_one()`, and atomic operators like `$addToSet`.
**Action:** Always prefer native MongoDB operations over Python-side list manipulation for database collections.
