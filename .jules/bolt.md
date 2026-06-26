## 2025-05-15 - Native MongoDB Operators vs In-Memory Processing

**Learning:** Fetching all user documents from MongoDB to perform simple aggregations (like counting users or filtering by flags) or to extract a single field (like user IDs for broadcasting) is a major performance bottleneck. In this codebase, `AdminHandler.get_system_stats` and broadcast loops were loading thousands of full user documents into memory, consuming significant RAM and network bandwidth.

**Action:**
1. Use `count_documents(filter)` for server-side counting.
2. Use `distinct(field, filter)` for efficient retrieval of unique values (like user IDs).
3. Offload as much processing as possible to the database engine to reduce data transfer and application-side CPU usage.
