## 2024-05-14 - [Native MongoDB Operations]
**Learning:** Fetching full collections into Python lists using `to_list(length=None)` and then calculating lengths or filtering in-memory is a major performance and memory bottleneck for large datasets. Native MongoDB operations like `count_documents()`, `distinct()`, and `find_one()` are significantly faster (3-4x in benchmarks) as they offload computation to the database engine.
**Action:** Always prefer native MongoDB aggregation and query methods over Python-side processing for statistics, existence checks, and ID-only fetches.

## 2024-05-14 - [Centralized Connection Management]
**Learning:** Initializing separate `AsyncIOMotorClient` instances in different modules leads to redundant connection pools and potential resource exhaustion.
**Action:** Use a centralized singleton for database connections (`base_db.py`) and share it across all database modules.
