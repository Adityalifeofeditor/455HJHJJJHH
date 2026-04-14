# Bolt's Journal - Critical Performance Learnings

## 2025-04-14 - Centralized Database Connection and Health Cache
**Learning:** Calling `admin.command('ping')` before every database operation to verify connection is a significant performance bottleneck.
**Action:** Implement a connection health cache (e.g., 30 seconds) in the central `Database` class. Only ping the server if the cache has expired.

## 2025-04-14 - Native MongoDB Operations vs In-Memory Processing
**Learning:** Fetching full collections (especially `to_list(length=None)`) into Python memory just to count documents or filter IDs is extremely inefficient for both memory and latency.
**Action:** Use native MongoDB operations like `count_documents({})` and `distinct("field")` which are ~3-4x faster and use minimal memory.

## 2025-04-14 - Atomic Upserts for User Management
**Learning:** The pattern of `fetch all users -> check if exists in list -> insert if not` is an $O(N)$ operation that becomes a major bottleneck as the user base grows.
**Action:** Use atomic `update_one` with `$setOnInsert` and `upsert=True` to achieve $O(1)$ user additions without race conditions.
