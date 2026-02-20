## 2025-01-24 - MongoDB Performance Anti-pattern
**Learning:** Fetching all documents from a collection into a Python list via `to_list(length=None)` just to perform counts or membership checks is a massive performance bottleneck. It consumes excessive memory and CPU on the bot and generates high network I/O.
**Action:** Always prefer native MongoDB operations: `count_documents()` for counts, `distinct()` for fetching lists of IDs, and `find_one()` for existence checks. Use atomic operators like `$addToSet` and `$pull` for list modifications to save roundtrips.

## 2025-01-24 - Database Connection Management
**Learning:** Initializing a new `AsyncIOMotorClient` in every module creates redundant connection pools, leading to wasted resources.
**Action:** Centralize the `MongoClient` in a base module (e.g., `base_db.py`) and share the instance across all database-access modules.
