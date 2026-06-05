## 2025-05-15 - [Database Schema Fragmentation]
**Learning:** Legacy modules used 'user' as a primary key while newer ones used 'user_id'. Fetching all documents to count or check existence is a massive O(N) bottleneck.
**Action:** Use native MongoDB `count_documents`, `distinct`, and `find_one` with projections. Support both 'user' and 'user_id' in queries to maintain backward compatibility without breaking existing data.

## 2025-05-15 - [Centralized Connection Pooling]
**Learning:** Multiple modules creating their own `AsyncIOMotorClient` instances leads to connection exhaustion and inconsistent state.
**Action:** Centralize database access through a `db` singleton in `base_db.py` and export it via `__init__.py`.
