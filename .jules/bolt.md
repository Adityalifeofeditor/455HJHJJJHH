## 2025-05-15 - [MongoDB O(N) membership check bottleneck]
**Learning:** Legacy database modules often use `get_users()` to fetch a full list of IDs for existence checks. This creates an O(N) bottleneck in memory and network bandwidth. Replacing this with native MongoDB `find_one()` (O(1)) and `update_one(upsert=True)` significantly improves performance and reduces race conditions.
**Action:** Always prefer native MongoDB operators for existence, insertion, and aggregation. Use `distinct()` for batch ID retrieval instead of full document scans.
