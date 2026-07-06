# Bolt's Performance Journal ⚡

## 2025-05-15 - [Database Connection & Retrieval Bottleneck]
**Learning:** Multiple redundant MongoDB connection pools and in-memory full-document retrieval were identified as major performance bottlenecks. Loading thousands of documents just to get user IDs for broadcasts is an O(N) memory and IO anti-pattern.
**Action:** Centralize the database client into a singleton in `base_db.py` to maintain a single connection pool. Implement native MongoDB `distinct` operator for O(1) memory overhead when fetching user IDs.
