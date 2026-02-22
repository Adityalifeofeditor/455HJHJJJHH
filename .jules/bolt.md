## 2026-02-22 - Optimized MongoDB User Lookups
**Learning:** Fetching all documents into memory to perform membership checks or counts is a significant performance anti-pattern in MongoDB. Native operations like `distinct()` and `find_one()` are order-of-magnitude faster.
**Action:** Always prefer native MongoDB operators (`count_documents`, `distinct`, `find_one`) over Python-side filtering for collection-wide operations.
