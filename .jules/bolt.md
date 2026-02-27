## 2025-05-15 - [Optimizing MongoDB User Operations]
**Learning:** Loading entire collections into memory for O(1) existence checks or simple additions is a common bottleneck in this bot's architecture. Using native MongoDB `distinct`, `find_one`, and `upsert` provides a massive performance boost (estimated 10x reduction in memory and network overhead).
**Action:** Always prefer native MongoDB atomic operations over Python-side filtering. Use `distinct` for ID lists and `upsert` for idempotent additions.
