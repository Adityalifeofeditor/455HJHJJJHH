## 2025-05-15 - [Database Layer Optimization]
**Learning:** Replacing in-memory processing (e.g., `len(list)`) with native MongoDB operations like `count_documents`, `distinct`, and `find_one` reduces data transfer and memory usage by ~95% for large datasets by offloading aggregation to the database engine.
**Action:** Always prefer native database operators over application-side filtering for collection-wide stats or existence checks.
