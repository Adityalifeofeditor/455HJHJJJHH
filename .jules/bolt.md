## 2025-10-27 - [Optimization of User Management]
**Learning:** Fetching all documents into memory using `to_list(length=None)` for simple count or existence checks is a massive performance bottleneck in MongoDB-based Telegram bots. Using native `count_documents`, `distinct`, and `find_one` is O(1) or O(log n) compared to O(n) in Python.
**Action:** Always prefer native MongoDB aggregation or query operators over fetching full lists for summary statistics.

## 2025-10-27 - [Connection Pooling]
**Learning:** Each module creating its own `AsyncIOMotorClient` results in many redundant TCP connections and handshakes, slowing down startup and database operations.
**Action:** Centralize the database connection in a single shared instance (e.g., `base_db.py`) and use a connection pool (`maxPoolSize`).
