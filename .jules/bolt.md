## 2025-05-14 - [MongoDB O(N) Anti-pattern]
**Learning:** Found a recurring pattern where the bot fetches all user documents into memory (O(N)) just to check for user existence or count specific attributes. This causes massive performance degradation as the user base grows.
**Action:** Use native MongoDB operations: `distinct()` for list of IDs, `find_one()` for existence checks, `count_documents()` for stats, and `update_one` with `upsert=True` to eliminate redundant checks.
