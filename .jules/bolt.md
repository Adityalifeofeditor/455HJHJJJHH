## 2026-03-24 - [Database Optimization: O(N) to O(1) Lookups]
**Learning:** Fetching full MongoDB collections into application memory for simple existence checks or incremental additions is a major performance anti-pattern. Using native operations like `find_one` and `update_one(upsert=True)` drastically reduces memory pressure and network overhead.
**Action:** Always prefer targeted MongoDB queries and atomic operations over application-side list processing for large datasets.
