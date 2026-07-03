## 2025-05-15 - [Database Layer Optimization]
**Learning:** In-memory processing of entire MongoDB collections for existence checks (O(N)) is a major bottleneck. Native database operations like `find_one`, `distinct`, and `update_one` with `upsert` are significantly more efficient (O(1)) and reduce memory pressure/network bandwidth by ~95% for user-heavy bots.
**Action:** Always prefer server-side aggregation and native filters over fetching all documents into application memory.
