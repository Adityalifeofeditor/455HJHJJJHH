## 2024-04-18 - Optimized User Database Operations

**Learning:** Native MongoDB operations like `count_documents`, `distinct`, and `find_one` significantly outperform O(N) in-memory processing (e.g., fetching a whole collection and using `len()` or `in`). In a simulated environment with 10,000 users, `distinct` was ~2.8x faster for ID retrieval and `count_documents` was ~3.4x faster for statistics.

**Action:** Always prefer native database aggregations and projections over fetching full documents for simple count or existence checks. Use atomic operations like `$setOnInsert` with `upsert=True` to minimize round-trips and avoid race conditions.
