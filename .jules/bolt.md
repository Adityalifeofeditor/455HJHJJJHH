## 2025-05-15 - [Database Performance Bottlenecks]
**Learning:** The codebase suffers from severe performance anti-patterns in database interactions. Specifically:
1. **O(N) In-memory Processing**: Modules like `usersdb.py`, `admin.py`, and `queue.py` fetch the entire user collection into memory to perform simple counts or existence checks. This leads to linear time complexity and high memory usage as the user base grows.
2. **Connection Fragmentation**: Multiple modules (`usersdb.py`, `settings_db.py`, `database.py`) instantiate their own `AsyncIOMotorClient`, preventing effective connection pooling and increasing overhead.
3. **Redundant Logic**: Identical database operations are implemented multiple times across different modules with slight variations in schema handling (e.g., using 'user' vs 'user_id').

**Action:** Centralize database connectivity in a singleton `Database` class in `base_db.py`. Replace in-memory processing with native MongoDB operators like `find_one`, `count_documents`, and `distinct`. Standardize schema handling through a unified `UserDB` interface.
